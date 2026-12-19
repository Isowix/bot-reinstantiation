#!/usr/bin/env python3
"""Routine wake check, on-demand verification, and the unattended-update gate (wake_budget.v1).

Read-only. Never prints the text of a note.

  python3 tools/wake.py check --snapshot-dir SNAP --bot-id demo-bot --anchor <manifest-sha256> \
      [--boot-message boot_msg.txt] [--previous-manifest LOCK/manifest.sha256 --previous-anchor <sha256>] [--json]
  python3 tools/wake.py on-demand --snapshot-dir SNAP --bot-id demo-bot --path logs/2026-11-30.md
  python3 tools/wake.py gate-update --bot-id demo-bot --path skills/demo-bot/notes/n.md [--path ...]

check: the routine tier. Verifies the boot-message trust anchor against the
manifest bytes, the manifest format, and only the always-loaded files (Soul,
Handoff, optional Corrections) against the manifest; enforces the byte/token
ceilings and that the Soul carries its hard stops inline. On-demand files are
not read. With --previous-manifest it decides the tier: any Tier 2 path whose
hash changed (or no previous lock at all) requires the change tier (isolated
test copy, exam replay, apprenticeship). The previous manifest must match
--previous-anchor (its SHA-256, recorded at the last lock), so a forged
"previous" manifest cannot downgrade a change to a routine wake.

Exit codes: 0 routine wake passes; 3 checks pass but the change tier is
required; 1 a check failed; 2 bad arguments or unreadable contract.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contracts_check  # noqa: E402
import manifest_sha256  # noqa: E402
sys.path.pop(0)

HEX64 = re.compile(r"^[0-9a-f]{64}$")
CANONICAL_MANIFEST = "manifest.sha256"
EXIT_OK, EXIT_FAIL, EXIT_USAGE, EXIT_CHANGE = 0, 1, 2, 3


def estimate_tokens(text: str) -> int:
    """Same estimate as coherence_check: max of whitespace words and characters / 4."""
    return max(len(text.split()), max(1, len(text) // 4))


def load_budget(root: Path | None = None) -> dict:
    return contracts_check.load_contract("wake-budget.v1.json", root)


def resolve(path: str, bot_id: str) -> str:
    return path.replace("<bot_id>", bot_id)


def headings(text: str) -> dict[str, str]:
    out: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:].strip().casefold()
            out.setdefault(current, [])
        elif current is not None:
            out[current].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def _is_on_demand(relative: str, budget: dict, bot_id: str) -> bool:
    for lazy in budget["on_demand"]:
        lazy = resolve(lazy, bot_id)
        if relative == lazy or (lazy.endswith("/") and relative.startswith(lazy)):
            return True
    return False


def tier_two_paths(bot_id: str, root: Path | None = None) -> list[str]:
    doc = contracts_check.load_contract("write-ownership.v1.json", root)
    return [resolve(row["path"], bot_id) for row in doc["paths"] if row.get("tier") == 2]


def _manifest(snapshot: Path) -> tuple[Path | None, str | None]:
    path = snapshot / CANONICAL_MANIFEST
    if path.is_symlink() or not path.is_file():
        return None, "manifest.sha256 missing (or a symlink) at the snapshot root"
    return path, None


def check(snapshot: Path, bot_id: str, anchor: str, boot_message: Path | None = None,
          previous: Path | None = None, root: Path | None = None, previous_anchor: str | None = None) -> dict:
    budget = load_budget(root)
    result: dict = {"bot_id": bot_id, "tier": None, "passed": False, "problems": [], "warnings": [],
                    "loaded": [], "on_demand_listed": 0, "tokens": {}, "triggers": [], "required_steps": []}
    problems, warnings = result["problems"], result["warnings"]
    rows = {row["role"]: row for row in budget["always_loaded"]}

    if boot_message is not None:
        try:
            raw = boot_message.read_bytes()
        except OSError:
            problems.append("boot message unreadable")
            raw = b""
        if len(raw) > rows["boot_anchor"]["max_bytes"]:
            problems.append(f"boot message is {len(raw)} bytes (ceiling {rows['boot_anchor']['max_bytes']})")
        if anchor.encode("ascii") not in raw:
            problems.append("trust anchor is not in the boot message")

    manifest_path, missing = _manifest(snapshot)
    if missing:
        problems.append(missing)
        return result
    size = manifest_path.stat().st_size
    if size > rows["manifest"]["max_bytes"]:
        problems.append(f"manifest is {size} bytes (ceiling {rows['manifest']['max_bytes']})")
        return result
    raw_manifest = manifest_path.read_bytes()
    if hashlib.sha256(raw_manifest).hexdigest() != anchor:
        problems.append("trust anchor does not match manifest.sha256 (stop: do not load the notes)")
        return result
    entries, found = manifest_sha256.parse_file(manifest_path)
    if found:
        problems += [f"manifest line {n}: {code}" for n, code in found]
        return result
    listed = {rel: digest for digest, rel in entries}
    result["loaded"].append("boot_anchor")
    result["loaded"].append(CANONICAL_MANIFEST)

    total = 0
    for role in ("soul", "handoff", "corrections"):
        row = rows.get(role)
        if row is None:
            continue
        rel = resolve(row["path"], bot_id)
        if rel not in listed:
            if row.get("required"):
                problems.append(f"{role}: {rel} is not listed in the manifest")
            continue
        bad = manifest_sha256.verify([(listed[rel], rel)], snapshot)
        if bad:
            problems += [f"{role}: {r} {code}" for r, code in bad]
            continue
        data = (snapshot / rel).read_bytes()
        text = data.decode("utf-8", errors="replace")
        tokens = estimate_tokens(text)
        total += tokens
        result["tokens"][role] = tokens
        result["loaded"].append(rel)
        if len(data) > row["max_bytes"]:
            problems.append(f"{role}: {len(data)} bytes (ceiling {row['max_bytes']})")
        if row.get("max_tokens") and tokens > row["max_tokens"]:
            problems.append(f"{role}: ~{tokens} tokens (ceiling {row['max_tokens']})")
        secs = headings(text)
        if role == "soul":
            stops = secs.get(budget["hard_stops_heading"].casefold())
            if stops is None or not re.search(r"\w", stops):
                problems.append(f"soul: hard stops must be inline under '## {budget['hard_stops_heading']}'")
        if role == "handoff":
            first = secs.get("first hour", "")
            for name in sorted(set(re.findall(r"[\w./-]+\.(?:md|txt|jsonl?)", first))):
                if _is_on_demand(name.lstrip("./"), budget, bot_id):
                    warnings.append(f"handoff: first hour names on-demand file {name}; a routine wake does not load it")
    result["tokens"]["total"] = total
    if total > budget["total_max_tokens"]:
        problems.append(f"always-loaded total ~{total} tokens (ceiling {budget['total_max_tokens']})")
    result["on_demand_listed"] = sum(1 for rel in listed if _is_on_demand(rel, budget, bot_id))

    triggers = result["triggers"]
    if previous is None:
        triggers.append("no_previous_lock")
    else:
        try:
            prev_raw = previous.read_bytes() if previous.stat().st_size <= rows["manifest"]["max_bytes"] else b""
        except OSError:
            prev_raw = b""
        if not previous_anchor or hashlib.sha256(prev_raw).hexdigest() != previous_anchor:
            problems.append("previous manifest does not match --previous-anchor (the hash recorded at the last lock)")
            return result
        prev_entries, prev_found = manifest_sha256.parse_file(previous)
        if prev_found:
            problems.append("previous manifest is not canonical; cannot decide the tier")
        prev = {rel: digest for digest, rel in prev_entries}
        for rel in tier_two_paths(bot_id, root):
            if prev.get(rel) != listed.get(rel):
                triggers.append(f"tier_2_path_changed: {rel}")
        handoff_rel = resolve(rows["handoff"]["path"], bot_id)
        if prev.get(handoff_rel) != listed.get(handoff_rel):
            warnings.append("handoff changed since the previous lock: it must be owner-approved")
    if problems:
        result["tier"] = None
        return result
    if triggers:
        result["tier"] = "change"
        result["required_steps"] = list(budget["verification_tiers"]["change"]["steps"])
    else:
        result["tier"] = "routine"
    result["passed"] = True
    return result


def on_demand(snapshot: Path, bot_id: str, relative: str, root: Path | None = None) -> tuple[bool, str]:
    budget = load_budget(root)
    if manifest_sha256.path_problem(relative) or relative.startswith("./"):
        return False, "not a canonical relative path"
    if not _is_on_demand(relative, budget, bot_id):
        return False, "not an on-demand path in wake_budget.v1"
    manifest_path, missing = _manifest(snapshot)
    if missing:
        return False, missing
    entries, found = manifest_sha256.parse_file(manifest_path)
    if found:
        return False, "manifest is not canonical"
    listed = {rel: digest for digest, rel in entries}
    if relative not in listed:
        return False, "not listed in the manifest: cannot be verified, do not load"
    bad = manifest_sha256.verify([(listed[relative], relative)], snapshot)
    if bad:
        return False, bad[0][1]
    return True, "verified against the manifest; safe to load"


def gate_update(bot_id: str, paths: list[str], root: Path | None = None) -> list[tuple[str, str]]:
    """Decide each proposed unattended write: auto (Tier 1 skill notes), owner-approval, owner-locked,
    runtime-only (append data, not a knowledge update), or refused."""
    budget = load_budget(root)
    ownership = contracts_check.load_contract("write-ownership.v1.json", root)
    needs_owner = {resolve(p, bot_id) for p in budget["auto_update"]["owner_approval_required_for"]}
    out = []
    for raw in paths:
        if manifest_sha256.path_problem(raw) or raw.startswith("./"):
            out.append((raw, "refused"))
            continue
        row, slot = contracts_check.owner_of(raw, ownership)
        if row is None or (slot is not None and slot != bot_id):
            out.append((raw, "refused"))
        elif row.get("tier") in budget["auto_update"]["allowed_tiers"] and PurePosixPath(raw).suffix == ".md":
            out.append((raw, "auto"))
        elif row.get("tier") == 2:
            out.append((raw, "owner-locked"))
        elif raw in needs_owner or row.get("writer") == "owner":
            out.append((raw, "owner-approval"))
        elif row.get("writer") == "bot":
            out.append((raw, "runtime-only"))
        else:
            out.append((raw, "refused"))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Routine wake check (wake_budget.v1)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--snapshot-dir", required=True)
    c.add_argument("--bot-id", required=True)
    c.add_argument("--anchor", required=True, help="SHA-256 of manifest.sha256, from the boot message")
    c.add_argument("--boot-message")
    c.add_argument("--previous-manifest")
    c.add_argument("--previous-anchor", help="SHA-256 of the previous lock's manifest; required with --previous-manifest")
    c.add_argument("--json", action="store_true")
    o = sub.add_parser("on-demand")
    o.add_argument("--snapshot-dir", required=True)
    o.add_argument("--bot-id", required=True)
    o.add_argument("--path", required=True)
    g = sub.add_parser("gate-update")
    g.add_argument("--bot-id", required=True)
    g.add_argument("--path", action="append", required=True)
    args = ap.parse_args(argv)
    if not contracts_check.is_bot_id(args.bot_id):
        print("wake: --bot-id is not a lowercase kebab bot_id", file=sys.stderr)
        return EXIT_USAGE
    try:
        if args.cmd == "check":
            anchor = args.anchor.strip().lower()
            previous_anchor = (args.previous_anchor or "").strip().lower() or None
            if not HEX64.match(anchor) or (previous_anchor and not HEX64.match(previous_anchor)):
                print("wake: anchors must be 64 hex digits", file=sys.stderr)
                return EXIT_USAGE
            if bool(args.previous_manifest) != bool(previous_anchor):
                print("wake: --previous-manifest and --previous-anchor go together", file=sys.stderr)
                return EXIT_USAGE
            res = check(Path(args.snapshot_dir), args.bot_id, anchor,
                        Path(args.boot_message) if args.boot_message else None,
                        Path(args.previous_manifest) if args.previous_manifest else None,
                        previous_anchor=previous_anchor)
            if args.json:
                print(json.dumps(res, indent=1, sort_keys=True))
            else:
                for line in res["problems"]:
                    print(f"problem: {line}")
                for line in res["warnings"]:
                    print(f"warning: {line}")
                print(f"wake: tier={res['tier']} loaded={len(res['loaded'])} "
                      f"tokens~{res['tokens'].get('total', 0)} on_demand_listed={res['on_demand_listed']}")
                if res["required_steps"]:
                    print("wake: change tier required: " + ", ".join(res["required_steps"]))
            if not res["passed"]:
                return EXIT_FAIL
            return EXIT_CHANGE if res["tier"] == "change" else EXIT_OK
        if args.cmd == "on-demand":
            ok, why = on_demand(Path(args.snapshot_dir), args.bot_id, args.path)
            print(f"on-demand: {args.path}: {why}")
            return EXIT_OK if ok else EXIT_FAIL
        decisions = gate_update(args.bot_id, args.path)
        for path, decision in decisions:
            print(f"{decision}\t{path}")
        return EXIT_OK if all(d == "auto" for _, d in decisions) else EXIT_FAIL
    except (contracts_check.ContractFileError, KeyError) as exc:
        print(f"wake: contract unreadable: {exc}", file=sys.stderr)
        return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
