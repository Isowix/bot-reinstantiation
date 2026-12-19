#!/usr/bin/env python3
"""Generic, read-only coherence check for agent reinstantiation notes.

Scans a notes snapshot (and optional boot files or templates) for missing
Soul/Handoff structure, snapshot-manifest coverage and drift, Soul token
budget, Soul/Handoff version alignment, boot-header drift, and secret-like
lines. Team-specific contradiction rules do not belong in this script.

Usage:
  python3 tools/coherence_check.py --snapshot-dir ./snapshot
  python3 tools/coherence_check.py --snapshot-dir ./snapshot --strict --report report.md
  python3 tools/coherence_check.py --snapshot-dir ./snapshot --manifest manifest.sha256
  python3 tools/coherence_check.py --boot-dir ./boots
  python3 tools/coherence_check.py --templates-dir ./templates

Shared contracts (Phase 1): secret patterns and the pointer exemption come from
contracts/redaction.v1.json (profile "notes"); manifest.sha256 is validated by
the shared tools/manifest_sha256.py (the same validator ShadowClone's
bundle-check uses); bot: must be a lowercase kebab bot_id (contracts/naming.v1.json).

Exit 0 = no errors (and no warnings unless --strict).
Exit 1 = errors, or warnings with --strict.
Pending findings do not fail the check.
The script never prints the text of a secret-like line.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contracts_check  # noqa: E402  (shared contract loader, same folder)
import manifest_sha256  # noqa: E402  (shared validator, same folder)
import wake  # noqa: E402  (wake_budget.v1 ceilings and the shared token estimate)
sys.path.pop(0)

SOUL_HEADINGS = [
    "Purpose",
    "Persona and voice",
    "Values and judgment calls",
    "Standing rules",
    "Domain knowledge and methods",
    "Tools and access",
    "Relationships",
    "Things never to do",
    "Reinstantiation script",
    "Changelog",
]
HANDOFF_HEADINGS = [
    "Purpose and how to use",
    "Standing rules",
    "First hour",
    "Open threads",
    "Snapshot verification",
]
FRONTMATTER_SOUL = ("type", "bot", "version", "updated", "approved_by")
FRONTMATTER_HANDOFF = ("type", "bot", "updated")

# Secret patterns and pointer phrasing live in contracts/redaction.v1.json (no copy here).
SECRET_PATTERNS = contracts_check.secret_patterns("notes")
POINTER_RE, _POINTER_DEFAULTS = contracts_check.pointer_exemption()
POINTER_EXEMPTION_DEFAULT = _POINTER_DEFAULTS["notes"]
SKIP_MARKERS = tuple(contracts_check.load_contract("redaction.v1.json")["notes_skip_markers"])
FRONTMATTER_KEY_RE = re.compile(r"^[a-z][a-z0-9_]*$")
SHA_RE = re.compile(r"\b([a-fA-F0-9]{64})\b")
HASH_LINE_RE = re.compile(
    r"[`*]*(?P<name>[^`*:|]+?\.(?:md|txt|markdown))[`*]*\s*[:\-]\s*[`*]*(?P<sha>[a-fA-F0-9]{64})[`*]*",
    re.I,
)
FILENAME_RE = re.compile(r"\b([\w./-]+\.(?:md|txt|markdown))\b", re.I)
SOUL_VER_RE = re.compile(r"Soul\s+v(\d+(?:\.\d+)*)", re.I)
WAKE_BUDGET = {row["role"]: row for row in wake.load_budget()["always_loaded"]}
WAKE_TOTAL = wake.load_budget()["total_max_tokens"]
DEFAULT_TOKEN_BUDGET = WAKE_BUDGET["soul"]["max_tokens"]
DECISION_CARD_MAX_BYTES = 4000
DECISION_CARD_HEADINGS = ("Context", "Options", "Trade-offs", "Default")
OPTION_RE = re.compile(r"^\s*[-*]\s*\*\*([A-C])\.\*\*", re.M)
POINTER_HINT_RE = re.compile(r"(`[^`]+`|\[[^\]]+\]\([^)]+\)|\b[DF]-\d+\b|#L\d+|\.md\b)")
MANIFEST_NAMES = ("manifest.sha256", "MANIFEST.sha256", "SHA256SUMS")
CANONICAL_MANIFEST = "manifest.sha256"

PENDING = "pending"
WARN = "warn"
ERROR = "error"


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse the first YAML frontmatter block that looks like Soul/Handoff metadata.

    Templates keep coaching above a BEGIN marker, so the block may not start at line 1.
    """
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].strip() == "---":
            meta: dict[str, str] = {}
            closed = False
            for j, line in enumerate(lines[i + 1 :], i + 1):
                if line.strip() == "---":
                    closed = True
                    break
                if ":" in line:
                    key, _, val = line.partition(":")
                    meta[key.strip()] = val.strip()
            if closed and any(k in meta for k in ("type", "bot", "version", "approved_by", "soul_version")):
                return meta
            i = (j + 1) if closed else i + 1
        else:
            i += 1
    return {}


def headings_in(text: str) -> set[str]:
    found = set()
    for line in text.splitlines():
        if line.startswith("## "):
            found.add(line[3:].strip().split("(")[0].strip())
    return found


def collect_markdown(root: Path) -> list[Path]:
    if not root.exists():
        return []
    return sorted(p for p in root.rglob("*.md") if p.is_file())


def estimate_tokens(text: str) -> int:
    """Rough estimate: max of whitespace tokens and characters/4 (shared with tools/wake.py)."""
    return wake.estimate_tokens(text)


def is_corrections_path(path: Path) -> bool:
    return path.name.lower() == "corrections.md"


def check_decision_card(rel: str, text: str, meta: dict[str, str], findings_add) -> None:
    """A flag is a bounded decision card: pointer, 2-3 options, trade-offs, a default that is one of them."""
    size = len(text.encode("utf-8"))
    if size > DECISION_CARD_MAX_BYTES:
        findings_add(ERROR, "decision-card", rel, "size", f"{size} bytes; a decision card is bounded at {DECISION_CARD_MAX_BYTES}")
    if not re.match(r"^F-\d+$", meta.get("id", "")):
        findings_add(ERROR, "decision-card", rel, "frontmatter", "id must be F-<n>")
    if meta.get("status") not in ("waiting", "chosen", "applied"):
        findings_add(ERROR, "decision-card", rel, "frontmatter", "status must be waiting, chosen, or applied")
    have = headings_in(text)
    for h in DECISION_CARD_HEADINGS:
        if not any(x.lower() == h.lower() for x in have):
            findings_add(ERROR, "decision-card", rel, "headings", f"missing heading: {h}")
    options = OPTION_RE.findall(section_text(text, "options"))
    if not 2 <= len(options) <= 3 or len(set(options)) != len(options):
        findings_add(ERROR, "decision-card", rel, "Options", f"needs 2-3 distinct options (A, B, C); found {len(options)}")
    if meta.get("default") not in options:
        findings_add(ERROR, "decision-card", rel, "frontmatter", "default must name one of the listed options")
    if not POINTER_HINT_RE.search(section_text(text, "context")):
        findings_add(ERROR, "decision-card", rel, "Context", "context needs a pointer (path, link, or D-/F- id)")


POINTER_EXEMPTION = POINTER_EXEMPTION_DEFAULT  # set from --pointer-exemption


def looks_like_pointer(line: str) -> bool:
    return POINTER_EXEMPTION and POINTER_RE.search(line) is not None


def bot_slug(value: str) -> str:
    """The one key for a bot: the bot_id itself, or the slug of a legacy display name."""
    value = value.strip()
    if contracts_check.is_bot_id(value):
        return value
    return contracts_check.slugify(value) or value


def parse_manifest(path: Path) -> tuple[dict[str, str], list[tuple[int, str]]]:
    """Strict manifest_sha256.v1 parse, shared with ShadowClone bundle-check."""
    entries, problems = manifest_sha256.parse_file(path)
    return {rel: digest for digest, rel in entries}, problems


def hashes_from_handoff(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    in_section = False
    for line in text.splitlines():
        if line.startswith("## "):
            title = line[3:].strip().lower()
            in_section = title.startswith("checked this write") or title.startswith("snapshot verification")
            continue
        if not in_section:
            continue
        m = HASH_LINE_RE.search(line)
        if m:
            out[Path(m.group("name").strip()).name] = m.group("sha").lower()
        else:
            for sh in SHA_RE.findall(line):
                # a bare hash in the Handoff is still a list entry we want to flag
                out.setdefault(f"unparsed-{sh[:8]}", sh.lower())
    return out


def section_text(text: str, startswith: str) -> str:
    lines = text.splitlines()
    chunks: list[str] = []
    in_sec = False
    for line in lines:
        if line.startswith("## "):
            in_sec = line[3:].strip().lower().startswith(startswith.lower())
            continue
        if in_sec:
            chunks.append(line)
    return "\n".join(chunks)


def first_hour_names(handoff_text: str) -> set[str]:
    names: set[str] = set()
    body = section_text(handoff_text, "first hour") + "\n" + section_text(handoff_text, "snapshot verification")
    for m in FILENAME_RE.finditer(body):
        names.add(Path(m.group(1)).name)
    return names


def find_manifest(snapshot: Path, explicit: str | None) -> Path | None:
    if explicit:
        return Path(explicit)
    for name in MANIFEST_NAMES:
        cand = snapshot / name
        if cand.is_file():
            return cand
    return None


def find_message_file(boot: Path) -> Path | None:
    name = boot.name
    candidates = []
    if name.endswith("_boot.txt"):
        stem = name[: -len("_boot.txt")]
        candidates += [boot.with_name(stem + "_boot_msg.txt"), boot.with_name(stem + "_msg.txt")]
    if name.endswith("boot.txt"):
        candidates.append(boot.with_name(name.replace("boot.txt", "boot_msg.txt")))
        candidates.append(boot.with_name(name.replace("boot.txt", "msg.txt")))
    for c in candidates:
        if c.exists():
            return c
    return None


def is_soul_path(path: Path) -> bool:
    lower = path.name.lower()
    return lower.endswith("soul.md") or " soul.md" in lower or lower.endswith("soul-template.md")


def is_handoff_path(path: Path) -> bool:
    lower = path.name.lower()
    return lower.endswith("handoff.md") or " handoff.md" in lower or lower.endswith("handoff-template.md")


def is_template_path(path: Path) -> bool:
    name = path.name.lower()
    return "template" in name or path.parts and "templates" in {p.lower() for p in path.parts}


def check_notes(
    files: list[Path],
    findings_add,
    *,
    snapshot: Path | None,
    templates_only: bool,
    token_budget: int,
    manifest: dict[str, str],
    manifest_path: Path | None,
) -> None:
    souls: list[tuple[Path, str, dict[str, str]]] = []
    handoffs: list[tuple[Path, str, dict[str, str]]] = []

    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.name
        meta = parse_frontmatter(text)

        if meta:
            for key in meta:
                if not FRONTMATTER_KEY_RE.match(key):
                    findings_add(WARN, "frontmatter-case", rel, "frontmatter", f"key {key!r} is not snake_case")
            bot = meta.get("bot", "")
            if bot and not (bot.startswith("<") and bot.endswith(">")) and not contracts_check.is_bot_id(bot):
                if contracts_check.slugify(bot):
                    findings_add(WARN, "bot-slug", rel, "frontmatter",
                                 "bot is a legacy display name; use the lowercase kebab bot_id and put the name in display_name")
                else:
                    findings_add(ERROR, "bot-slug", rel, "frontmatter", "bot is not a lowercase kebab bot_id and cannot be slugged")

        if meta.get("type") == "decision-card" and not is_template_path(path):
            check_decision_card(rel, text, meta, findings_add)

        if not is_template_path(path):
            role = "soul" if is_soul_path(path) else "handoff" if is_handoff_path(path) else "corrections" if is_corrections_path(path) else None
            if role is not None:
                row = WAKE_BUDGET[role]
                size = len(text.encode("utf-8"))
                if size > row["max_bytes"]:
                    findings_add(WARN, "wake-budget", rel, "size", f"{size} bytes exceed the {role} wake ceiling of {row['max_bytes']} (wake_budget.v1)")
                if role != "soul" and estimate_tokens(text) > row["max_tokens"]:
                    findings_add(WARN, "wake-budget", rel, "size", f"estimated {estimate_tokens(text)} tokens exceed the {role} wake ceiling of {row['max_tokens']} (wake_budget.v1)")

        if is_soul_path(path):
            souls.append((path, text, meta))
            for key in FRONTMATTER_SOUL:
                if key not in meta:
                    findings_add(ERROR, "soul-frontmatter", rel, "frontmatter", f"missing field {key}")
            if meta.get("type") and meta.get("type") != "soul":
                findings_add(WARN, "soul-frontmatter", rel, "frontmatter", "type is not 'soul'")
            if meta.get("approved_by") == "":
                findings_add(PENDING, "soul-approval", rel, "frontmatter", "approved_by is empty (expected for a draft)")
            have = headings_in(text)
            for h in SOUL_HEADINGS:
                if h not in have and not any(x.lower() == h.lower() for x in have):
                    findings_add(ERROR, "soul-heading", rel, "headings", f"missing heading: {h}")
            tokens = estimate_tokens(text)
            lines = text.count("\n") + 1
            budget = int(meta["token_budget"]) if meta.get("token_budget", "").isdigit() else token_budget
            if tokens > budget and not is_template_path(path):
                findings_add(
                    WARN,
                    "soul-token-budget",
                    rel,
                    "size",
                    f"estimated {tokens} tokens and {lines} lines exceed the token budget of {budget}; "
                    "do not omit hard stops to meet it",
                )
            elif not is_template_path(path):
                findings_add(
                    PENDING,
                    "soul-token-budget",
                    rel,
                    "size",
                    f"estimated {tokens} tokens, {lines} lines (budget {budget})",
                )

        if is_handoff_path(path):
            handoffs.append((path, text, meta))
            for key in FRONTMATTER_HANDOFF:
                if key not in meta:
                    findings_add(ERROR, "handoff-frontmatter", rel, "frontmatter", f"missing field {key}")
            have = headings_in(text)
            for h in HANDOFF_HEADINGS:
                if any(x.lower().startswith(h.lower()) for x in have):
                    continue
                # accept the retired heading as a migration warning
                if h == "Snapshot verification" and any(x.lower().startswith("checked this write") for x in have):
                    findings_add(
                        WARN,
                        "handoff-heading",
                        rel,
                        "headings",
                        "still uses 'Checked this write'; migrate hashes to MANIFEST.sha256 and the Snapshot verification heading",
                    )
                    continue
                findings_add(ERROR, "handoff-heading", rel, "headings", f"missing heading: {h}")
            listed = hashes_from_handoff(text)
            if listed:
                findings_add(
                    WARN,
                    "hash-list",
                    rel,
                    "Snapshot verification",
                    "hash list belongs in MANIFEST.sha256, not in the Handoff",
                )
                if any("handoff" in n.lower() for n in listed):
                    findings_add(
                        ERROR,
                        "hash-self",
                        rel,
                        "Snapshot verification",
                        "Handoff must not list a hash of itself; use the snapshot manifest and a boot-message trust anchor",
                    )

        # secret-like lines: report location only
        for i, line in enumerate(text.splitlines(), 1):
            if any(marker in line or marker in line.lower() for marker in SKIP_MARKERS):
                continue
            if looks_like_pointer(line):
                continue
            for pat in SECRET_PATTERNS:
                if pat.search(line):
                    findings_add(ERROR, "secret-like", rel, f"line {i}", "possible secret material; line text omitted")
                    break

    # Soul / Handoff version alignment (pairwise by bot name, else by folder)
    if souls and handoffs and not templates_only:
        for hp, ht, hm in handoffs:
            h_ver = hm.get("soul_version") or ""
            if not h_ver:
                m = SOUL_VER_RE.search(ht)
                if m:
                    h_ver = m.group(1)
            bot = bot_slug(hm.get("bot", ""))
            matches = [s for s in souls if not bot or bot_slug(s[2].get("bot", "")) == bot]
            if not matches and len(souls) == 1:
                matches = souls
            if not matches:
                findings_add(PENDING, "version-align", hp.name, "soul_version", "no matching Soul found to compare versions")
                continue
            for sp, st, sm in matches:
                s_ver = sm.get("version", "")
                if not h_ver:
                    findings_add(
                        WARN,
                        "version-align",
                        hp.name,
                        "soul_version",
                        f"Handoff does not name a Soul version; Soul {sp.name} is {s_ver or 'unversioned'}",
                    )
                elif s_ver and h_ver != s_ver:
                    findings_add(
                        ERROR,
                        "version-align",
                        hp.name,
                        "soul_version",
                        f"Handoff aligned with Soul v{h_ver} but {sp.name} is v{s_ver}",
                    )

    # Always-loaded total per bot (Soul + Handoff + shared Corrections), wake_budget.v1
    if not templates_only:
        corrections = sum(estimate_tokens(p.read_text(encoding="utf-8", errors="replace"))
                          for p in files if is_corrections_path(p) and not is_template_path(p))
        per_bot: dict[str, int] = {}
        for p, t, m in souls + handoffs:
            if is_template_path(p):
                continue
            key = bot_slug(m.get("bot", "")) or p.parent.name
            per_bot[key] = per_bot.get(key, 0) + estimate_tokens(t)
        for key, total in sorted(per_bot.items()):
            if total + corrections > WAKE_TOTAL:
                findings_add(WARN, "wake-budget", key, "always-loaded",
                             f"Soul + Handoff + Corrections estimated {total + corrections} tokens exceed the wake total of {WAKE_TOTAL} (wake_budget.v1)")

    # Manifest coverage of first-hour files
    if snapshot and manifest_path is not None and not templates_only:
        by_name = {p.name: p for p in snapshot.rglob("*") if p.is_file()}
        required: set[str] = set()
        for hp, ht, hm in handoffs:
            bot = hm.get("bot", "").strip("<>")
            display = hm.get("display_name", "").strip("<>")
            for name in {display, bot} - {"", "Name", "bot_id"}:
                required.add(f"{name} Soul.md")  # legacy file names
                required.add(f"{name} Handoff.md")
            required.add("Corrections.md")
            required |= first_hour_names(ht)
        # Always require any actual Soul/Handoff/Corrections present in the snapshot
        for name, path in by_name.items():
            lower = name.lower()
            if lower.endswith("soul.md") or lower.endswith("handoff.md") or lower == "corrections.md":
                required.add(name)
        for name in sorted(required):
            if name.startswith("<"):
                continue
            if name not in by_name and Path(name).name not in by_name:
                # not in the snapshot; only flag if the Handoff first-hour named it
                continue
            key_hit = name in manifest or Path(name).name in {Path(k).name for k in manifest}
            if not key_hit and manifest_path.exists():
                findings_add(
                    ERROR,
                    "manifest-coverage",
                    manifest_path.name,
                    name,
                    "first-hour file is not listed in the snapshot manifest",
                )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--snapshot-dir", help="Directory containing a notes snapshot")
    ap.add_argument("--boot-dir", help="Directory of *_boot.txt / *_msg.txt pairs")
    ap.add_argument("--manifest", help="Snapshot manifest (filename + sha256). Defaults to <snapshot>/MANIFEST.sha256 if present")
    ap.add_argument("--templates-dir", help="Scan templates for structure and secret-like lines (no hash coverage)")
    ap.add_argument("--soul-token-budget", type=int, default=DEFAULT_TOKEN_BUDGET, help=f"Warn if a filled Soul exceeds this estimated token budget (default {DEFAULT_TOKEN_BUDGET})")
    ap.add_argument("--report", help="Write a markdown table of findings")
    ap.add_argument("--strict", action="store_true", help="Treat warnings as failure")
    ap.add_argument(
        "--pointer-exemption",
        choices=("on", "off"),
        default="on" if POINTER_EXEMPTION_DEFAULT else "off",
        help="Skip secret-like lines that use pointer phrasing such as 'stored in' (redaction.v1 flag; default on for notes)",
    )
    args = ap.parse_args()
    global POINTER_EXEMPTION
    POINTER_EXEMPTION = args.pointer_exemption == "on"

    if not args.snapshot_dir and not args.boot_dir and not args.templates_dir:
        ap.error("provide --snapshot-dir, --boot-dir, and/or --templates-dir")

    findings: list[tuple[str, str, str, str, str]] = []

    def add(sev: str, rule: str, where: str, loc: str, msg: str) -> None:
        findings.append((sev, rule, where, loc, msg))

    snapshot = Path(args.snapshot_dir) if args.snapshot_dir else None
    files = collect_markdown(snapshot) if snapshot else []

    if snapshot and not snapshot.exists():
        add(ERROR, "snapshot-missing", str(snapshot), "-", "snapshot directory does not exist")

    manifest: dict[str, str] = {}
    manifest_path: Path | None = None
    if snapshot:
        manifest_path = find_manifest(snapshot, args.manifest)
        if args.manifest and manifest_path is not None and not manifest_path.exists():
            add(ERROR, "manifest-missing", str(manifest_path), "-", "manifest file does not exist")
            manifest_path = None
        elif manifest_path and manifest_path.exists():
            manifest, manifest_problems = parse_manifest(manifest_path)
            for number, code in manifest_problems:
                rule = "manifest-self" if code == "self-listed" else "manifest-format"
                add(ERROR, rule, manifest_path.name, f"line {number}", f"{code} (manifest_sha256.v1: '<sha256>  <relative_path>', lowercase hex)")
            if manifest_path.name != CANONICAL_MANIFEST:
                add(WARN, "manifest-name", manifest_path.name, "-", f"legacy manifest file name; rename to {CANONICAL_MANIFEST}")
            if not manifest and not manifest_problems:
                add(WARN, "manifest-empty", manifest_path.name, "-", "manifest has no hash entries")
        elif snapshot.exists() and not args.templates_dir:
            add(WARN, "manifest-missing", str(snapshot), "-", "no MANIFEST.sha256 in the snapshot")

    if files:
        check_notes(
            files,
            add,
            snapshot=snapshot,
            templates_only=False,
            token_budget=args.soul_token_budget,
            manifest=manifest,
            manifest_path=manifest_path,
        )

    if manifest and snapshot and manifest_path is not None:
        # Paths are relative to the manifest's folder, as with sha256sum -c.
        entries = [(digest, rel) for rel, digest in manifest.items()]
        label = manifest_path.name
        try:
            manifest_path.resolve().relative_to(snapshot.resolve())
            base = manifest_path.parent
        except ValueError:
            base = snapshot  # an explicit manifest kept outside the snapshot names snapshot-relative paths
        for rel, code in manifest_sha256.verify(entries, base):
            if code == "placeholder":
                add(PENDING, "manifest-placeholder", label, rel, "placeholder hash not yet replaced")
            elif code == "missing":
                add(ERROR, "manifest-missing-file", label, rel, "manifest names a file not in the snapshot")
            elif code == "mismatch":
                add(ERROR, "manifest-mismatch", label, rel, "snapshot SHA-256 does not match the manifest")
            else:
                add(ERROR, "manifest-path", label, rel, f"refused: {code}")

    if args.templates_dir:
        tdir = Path(args.templates_dir)
        if not tdir.exists():
            add(ERROR, "templates-missing", str(tdir), "-", "templates directory does not exist")
        else:
            tfiles = collect_markdown(tdir)
            if not tfiles:
                add(PENDING, "templates-none", str(tdir), "-", "no markdown templates found")
            check_notes(
                tfiles,
                add,
                snapshot=None,
                templates_only=True,
                token_budget=args.soul_token_budget,
                manifest={},
                manifest_path=None,
            )

    boot_root = Path(args.boot_dir) if args.boot_dir else None
    if boot_root:
        if not boot_root.exists():
            add(ERROR, "boot-dir-missing", str(boot_root), "-", "boot directory does not exist")
        else:
            boots = sorted(boot_root.rglob("*_boot.txt")) + sorted(boot_root.rglob("*boot.txt"))
            seen = set()
            unique_boots = []
            for b in boots:
                if b.resolve() not in seen:
                    seen.add(b.resolve())
                    unique_boots.append(b)
            if not unique_boots:
                add(PENDING, "boot-none", str(boot_root), "-", "no boot files found")
            for boot in unique_boots:
                msg = find_message_file(boot)
                if msg is None:
                    add(ERROR, "boot-msg-missing", boot.name, "-", "no matching message file")
                    continue
                lines = boot.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
                if len(lines) < 8:
                    add(ERROR, "boot-header", boot.name, "-", "boot file has fewer than eight lines")
                    continue
                stripped = "".join(lines[7:])
                expected = msg.read_text(encoding="utf-8", errors="replace")
                if stripped != expected:
                    add(ERROR, "boot-strip-mismatch", boot.name, msg.name, "awk-style strip from line 8 does not match the message file")

    order = {ERROR: 0, WARN: 1, PENDING: 2}
    findings.sort(key=lambda f: (order.get(f[0], 9), f[1], f[2], f[3]))

    errors = sum(1 for f in findings if f[0] == ERROR)
    warnings = sum(1 for f in findings if f[0] == WARN)
    pending = sum(1 for f in findings if f[0] == PENDING)

    def table(rows: list[tuple[str, str, str, str, str]]) -> str:
        lines = ["| Severity | Rule | File | Location | Message |", "|---|---|---|---|---|"]
        if not rows:
            lines.append("| — | — | — | — | no findings |")
        for sev, rule, where, loc, msg in rows:
            lines.append(f"| {sev} | {rule} | {where} | {loc} | {msg} |")
        return "\n".join(lines) + "\n"

    header = f"Coherence check: {errors} error(s), {warnings} warning(s), {pending} pending.\n"
    body = header + "\n" + table(findings)
    sys.stdout.write(body)
    if args.report:
        Path(args.report).write_text(body, encoding="utf-8")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
