# Licensed under the MIT + NO CLAUDE License (MITNC-1.0). See LICENSE.
"""Phase 1 shared contracts in agent-reinstantiation.

Pins, bot_id slug, the manifest.sha256 vector through coherence_check.py, the
notes redaction profile and pointer flag, single-writer ownership and Tier 1
skill notes, and the private terms file staying out of git and exports.
Synthetic data only. Never prints a private term.
"""

import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
VECTORS = ROOT / "contracts" / "test-vectors"


def _load(name):
    spec = importlib.util.spec_from_file_location(name, TOOLS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cc = _load("contracts_check")
ms = _load("manifest_sha256")


def coherence(*args):
    r = subprocess.run([sys.executable, str(TOOLS / "coherence_check.py"), *args],
                       capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1"})
    return r.returncode, r.stdout + r.stderr


def _git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, check=False)


SOUL = """---
type: soul
bot: {bot}
display_name: Demo Bot
version: 0.1
updated: 2026-11-30
approved_by:
---
# Demo Soul
{headings}
"""
HANDOFF = """---
type: handoff
bot: {bot}
soul_version: 0.1
updated: 2026-11-30
---
# Demo Handoff
## Purpose and how to use
## Standing rules
## First hour
## Open threads
## Snapshot verification
See manifest.sha256.
"""


def _soul(bot="demo-bot"):
    names = ["Purpose", "Persona and voice", "Values and judgment calls", "Standing rules",
             "Domain knowledge and methods", "Tools and access", "Relationships", "Things never to do",
             "Reinstantiation script", "Changelog"]
    return SOUL.format(bot=bot, headings="\n".join(f"## {h}\ntext" for h in names))


class PinsTests(unittest.TestCase):
    def test_shared_files_match_pins(self):
        self.assertEqual(cc.check_pins(ROOT), [])

    def test_cli_clean(self):
        r = subprocess.run([sys.executable, str(TOOLS / "contracts_check.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)


class BotIdTests(unittest.TestCase):
    def test_vector(self):
        vec = json.loads((VECTORS / "bot_id.v1.json").read_text(encoding="utf-8"))
        for v in vec["valid"]:
            self.assertTrue(cc.is_bot_id(v), v)
        for v in vec["invalid"]:
            self.assertFalse(cc.is_bot_id(v), v)
        for display, expected in vec["slugify"]:
            self.assertEqual(cc.slugify(display), expected, display)

    def test_templates_use_the_slug_placeholder(self):
        for name in ("Soul-template.md", "Handoff-template.md", "disagreement-log-template.md",
                     "graduation-criteria-template.md"):
            text = (ROOT / "templates" / name).read_text(encoding="utf-8")
            self.assertIn("bot: <bot_id>", text, name)
            self.assertNotIn("bot: <Name>", text, name)

    def test_coherence_bot_slug_rules(self):
        for bot, rule_sev in (("demo-bot", None), ("Demo Bot", "warn"), ("D\u00e9mo", "error")):
            with tempfile.TemporaryDirectory() as d:
                (Path(d) / "soul.md").write_text(_soul(bot), encoding="utf-8")
                (Path(d) / "handoff.md").write_text(HANDOFF.format(bot=bot), encoding="utf-8")
                _code, out = coherence("--snapshot-dir", d)
            rows = [line for line in out.splitlines() if "| bot-slug |" in line]
            if rule_sev is None:
                self.assertEqual(rows, [], bot)
            else:
                self.assertTrue(rows and all(line.startswith(f"| {rule_sev} ") for line in rows), (bot, rows))
            self.assertNotIn("version-align", "\n".join(l for l in out.splitlines() if l.startswith("| error")))


class ManifestVectorTests(unittest.TestCase):
    """coherence_check.py and ShadowClone bundle-check run one validator; this vector is shared."""

    def setUp(self):
        self.cases = json.loads((VECTORS / "manifest_sha256.v1.json").read_text(encoding="utf-8"))["cases"]

    def _snapshot(self, d, case):
        for rel, text in case["files"].items():
            p = Path(d) / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        (Path(d) / case["manifest_name"]).write_bytes(case["text"].encode("utf-8"))

    def test_validator_matches_vector(self):
        for case in self.cases:
            entries, problems = ms.parse(case["text"], case["manifest_name"])
            self.assertEqual([list(e) for e in entries], case["entries"], case["name"])
            self.assertEqual([list(p) for p in problems], case["problems"], case["name"])
            with tempfile.TemporaryDirectory() as d:
                self._snapshot(d, case)
                self.assertEqual([list(p) for p in ms.verify(entries, Path(d))], case["verify"], case["name"])

    def test_coherence_check_reports_the_same_problems(self):
        rule_for = {"self-listed": "manifest-self"}
        verify_rule = {"mismatch": "manifest-mismatch", "missing": "manifest-missing-file",
                       "placeholder": "manifest-placeholder"}
        for case in self.cases:
            with tempfile.TemporaryDirectory() as d:
                self._snapshot(d, case)
                code, out = coherence("--snapshot-dir", d)
            got = sorted((line.split("|")[2].strip(), line.split("|")[4].strip())
                         for line in out.splitlines()
                         if line.startswith("| ") and "manifest-" in line.split("|")[2]
                         and line.split("|")[2].strip() not in ("manifest-coverage", "manifest-name"))
            want = sorted([(rule_for.get(c, "manifest-format"), f"line {n}") for n, c in case["problems"]]
                          + [(verify_rule[c], rel) for rel, c in case["verify"]])
            self.assertEqual(got, want, case["name"])
            if case["problems"] or any(c != "placeholder" for _, c in case["verify"]):
                self.assertEqual(code, 1, case["name"])

    def test_dotslash_vault_shapes_pass_strict_coherence(self):
        """Owner decision: one leading './' is normalised away; '..', duplicates after normalising still fail."""
        for name in ("vault-shape-dotslash-manifest-nested", "vault-shape-dotslash-sha256sums", "vault-shape-dotslash-deep"):
            case = next(c for c in self.cases if c["name"] == name)
            self.assertEqual(ms.parse(case["text"], case["manifest_name"])[1], [], name)
            with tempfile.TemporaryDirectory() as d:
                self._snapshot(d, dict(case, manifest_name="manifest.sha256"))
                _code, out = coherence("--snapshot-dir", d)
            bad = [l for l in out.splitlines() if l.startswith("| ") and l.split("|")[2].strip() in
                   ("manifest-format", "manifest-mismatch", "manifest-missing-file", "manifest-self")]
            self.assertEqual(bad, [], name)
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "soul.md").write_text("alpha soul\n", encoding="utf-8")
            h = ms.file_sha256(Path(d) / "soul.md")
            (Path(d) / "manifest.sha256").write_text(f"{h}  ./soul.md\n{h}  soul.md\n{h}  ./../soul.md\n", encoding="utf-8")
            code, out = coherence("--snapshot-dir", d)
        self.assertEqual(code, 1)
        self.assertIn("line 2", out)
        self.assertIn("line 3", out)

    def test_legacy_manifest_name_warns(self):
        case = self.cases[0]
        with tempfile.TemporaryDirectory() as d:
            self._snapshot(d, dict(case, manifest_name="MANIFEST.sha256"))
            (Path(d) / "manifest.sha256").unlink(missing_ok=True)
            _code, out = coherence("--snapshot-dir", d)
        self.assertIn("| warn | manifest-name |", out)

    def test_symlink_in_manifest_is_refused(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as outside:
            secret = Path(outside) / "x.md"
            secret.write_text("outside\n", encoding="utf-8")
            (Path(d) / "link.md").symlink_to(secret)
            (Path(d) / "manifest.sha256").write_text(ms.file_sha256(secret) + "  link.md\n", encoding="utf-8")
            code, out = coherence("--snapshot-dir", d)
        self.assertEqual(code, 1)
        self.assertIn("refused: symlink", out)

    def test_template_manifest_is_canonical(self):
        entries, problems = ms.parse_file(ROOT / "templates" / "manifest.sha256")
        self.assertEqual(problems, [])
        self.assertTrue(all(d == "0" * 64 for d, _ in entries))
        self.assertFalse((ROOT / "templates" / "MANIFEST.sha256").exists())


class RedactionTests(unittest.TestCase):
    def test_vector_notes_profile_and_pointer_flag(self):
        vec = json.loads((VECTORS / "redaction.v1.json").read_text(encoding="utf-8"))
        for line in vec["lines"]:
            with tempfile.TemporaryDirectory() as d:
                (Path(d) / "note.md").write_text(line["text"] + "\n", encoding="utf-8")
                _c, out = coherence("--snapshot-dir", d)
                _c, off = coherence("--snapshot-dir", d, "--pointer-exemption", "off")
            self.assertEqual("secret-like" in out, line["notes"], line["text"])
            self.assertNotIn(line["text"], out)  # the line itself is never printed
            pointer_line = cc.pointer_exemption()[0].search(line["text"]) is not None
            raw_hit = any(p.search(line["text"]) for p in cc.secret_patterns("notes"))
            self.assertEqual("secret-like" in off, raw_hit, line["text"])
            if pointer_line and raw_hit:
                self.assertNotIn("secret-like", out)

    def test_no_duplicate_regex_left_in_coherence_check(self):
        src = (TOOLS / "coherence_check.py").read_text(encoding="utf-8")
        doc = cc.load_contract("redaction.v1.json")
        for item in doc["secret_patterns"]:
            self.assertNotIn(item["pattern"], src, item["id"])
        self.assertNotIn("stored in|lives in", src)
        leak = (TOOLS / "leak_check.py").read_text(encoding="utf-8")
        for p in doc["leak_patterns"]:
            self.assertNotIn(p, leak)

    def test_fails_closed_without_contract(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copytree(TOOLS, Path(d) / "tools")
            r = subprocess.run([sys.executable, str(Path(d) / "tools" / "coherence_check.py"),
                                "--templates-dir", str(ROOT / "templates")], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)


class OwnershipAndSkillTests(unittest.TestCase):
    NOTE = ("---\nschema: shadowclone.skill.v1\nbot_id: demo-bot\ntier: 1\nwriter: librarian\nsource: execution\n"
            "escalation_id: null\nverified_by: synthetic check passed\nreview_by: 2027-01-31\nupdated: 2026-11-30\n---\nx\n")

    def test_ownership_contract_clean_and_tiers_hold(self):
        doc = cc.load_contract("write-ownership.v1.json")
        self.assertEqual(cc.check_ownership(doc), [])
        self.assertEqual({r["writer"] for r in doc["paths"] if r["tier"] == 2}, {"owner"})
        self.assertTrue(all(r["path"].startswith("skills/") for r in doc["paths"] if r["tier"] == 1))

    def test_skill_notes_single_writer(self):
        doc = cc.load_contract("write-ownership.v1.json")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "skills" / "demo-bot" / "notes"
            p.mkdir(parents=True)
            (p / "a.md").write_text(self.NOTE, encoding="utf-8")
            self.assertEqual(cc.check_skills_dir(Path(d), doc), [])
            (p / "b.md").write_text(self.NOTE.replace("writer: librarian", "writer: bot"), encoding="utf-8")
            out = "\n".join(cc.check_skills_dir(Path(d), doc))
            self.assertIn("concurrent writers", out)
            self.assertIn("not the single owner", out)

    def test_docs_describe_the_contract(self):
        tiers = (ROOT / "docs" / "integration" / "05-knowledge-tiers.md").read_text(encoding="utf-8")
        single = (ROOT / "docs" / "integration" / "08-single-writer.md").read_text(encoding="utf-8")
        self.assertIn("shadowclone.skill.v1", tiers)
        self.assertIn("skill notes only", tiers)
        self.assertIn("contracts_check.py", single)
        for row in cc.load_contract("write-ownership.v1.json")["paths"]:
            self.assertIn(f"`{row['path']}`", tiers)


class PrivateTermsFileTests(unittest.TestCase):
    """private/redaction-terms.json is git-ignored and never in an export of this repo."""

    def setUp(self):
        if not (ROOT / ".git").exists():
            self.skipTest("not a git checkout")

    def test_git_ignored_and_never_tracked(self):
        for rel in ("private/redaction-terms.json", "private/x.json", "a/redaction-terms.json",
                    "redaction-terms.json.bak", "x.private.json"):
            self.assertEqual(_git("check-ignore", "-q", "--no-index", rel).returncode, 0, rel)
        self.assertEqual(_git("check-ignore", "-q", "--no-index", "examples/redaction-terms.example.json").returncode, 1)
        tracked = _git("ls-files", "-z").stdout.decode().split("\0")
        self.assertEqual([t for t in tracked if t.startswith("private/") or t.endswith("redaction-terms.json")], [])
        self.assertIn("export-ignore: set",
                      _git("check-attr", "export-ignore", "--", "private/redaction-terms.json").stdout.decode())

    def test_git_archive_excludes_it(self):
        data = subprocess.run(["git", "-C", str(ROOT), "archive", "--format=tar", "HEAD"],
                              capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(data)) as tf:
            names = tf.getnames()
        self.assertTrue(names)
        self.assertEqual([n for n in names if n.startswith("private/") or n.endswith("redaction-terms.json")], [])

    def test_tracked_tree_leak_clean(self):
        r = subprocess.run([sys.executable, str(TOOLS / "leak_check.py"), "--tracked"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])

    def test_hooks_installed_shape(self):
        pre = (TOOLS / "hooks" / "pre-commit").read_text(encoding="utf-8")
        msg = (TOOLS / "hooks" / "commit-msg").read_text(encoding="utf-8")
        self.assertIn('leak_check.py" --staged', pre)
        self.assertIn("contracts_check.py", pre)
        self.assertIn('leak_check.py" --message "$1"', msg)

    def test_example_is_placeholders_only(self):
        doc = json.loads((ROOT / "examples" / "redaction-terms.example.json").read_text(encoding="utf-8"))
        self.assertEqual(doc["schema"], cc.load_contract("redaction.v1.json")["private_terms_schema"])
        self.assertTrue(all(t.startswith("<") for t in doc["terms"]))


class AttackRegressionTests(unittest.TestCase):
    """Fixes from the Phase 1 second-reviewer attack (P1 staged drift, P2 cross-repo drift, P3 unusable terms)."""

    def _repo_copy(self, d):
        import os
        repo = Path(d) / "repo"
        shutil.copytree(ROOT / "tools", repo / "tools")
        shutil.copytree(ROOT / "contracts", repo / "contracts")
        for logical, local in (("tools/manifest_sha256.py", "shadowclone/manifest_sha256.py"),):
            if (ROOT / local).is_file():
                (repo / "shadowclone").mkdir(exist_ok=True)
                shutil.copy2(ROOT / local, repo / local)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", HOME=d)
        return repo, env

    def test_p1_pre_commit_checks_the_index_not_the_work_tree(self):
        if shutil.which("git") is None:
            self.skipTest("git not available")
        with tempfile.TemporaryDirectory() as d:
            repo, env = self._repo_copy(d)

            def git(*a):
                return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, env=env)

            git("init", "-q")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@localhost")
            git("config", "core.hooksPath", "tools/hooks")
            (repo / ".gitignore").write_text("/private/\n", encoding="utf-8")
            git("add", "-A")
            self.assertEqual(git("commit", "-q", "-m", "base").returncode, 0)
            target = repo / "contracts" / "naming.v1.json"
            good = target.read_bytes()
            target.write_bytes(good + b" ")
            git("add", "contracts/naming.v1.json")
            target.write_bytes(good)  # work tree looks clean, index is drifted
            self.assertNotEqual(git("commit", "-q", "-m", "drift").returncode, 0)

    def test_p2_compare_with_catches_a_one_repo_edit(self):
        import hashlib
        import re as _re
        with tempfile.TemporaryDirectory() as d:
            repo, _env = self._repo_copy(d)
            self.assertEqual(cc.compare_with(repo, ROOT), [])
            p = repo / "contracts" / "naming.v1.json"
            p.write_bytes(p.read_bytes().replace(b"63", b"200"))
            pins = repo / "contracts" / "SHARED.sha256"
            text = pins.read_text(encoding="utf-8")
            text = _re.sub(r"^[0-9a-f]{64}  contracts/naming.v1.json$",
                           hashlib.sha256(p.read_bytes()).hexdigest() + "  contracts/naming.v1.json", text, flags=_re.M)
            pins.write_text(text, encoding="utf-8")
            self.assertEqual(cc.check_pins(repo), [])  # passes its own pins ...
            self.assertIn("contracts/SHARED.sha256 differs between the two repos", cc.compare_with(repo, ROOT))

    def test_p3_present_but_unusable_terms_file_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            repo, env = self._repo_copy(d)
            subprocess.run(["git", "-C", str(repo), "init", "-q"], env=env, check=True)
            (repo / "private").mkdir()
            terms = repo / "private" / "redaction-terms.json"
            for body in ('{"schema": "shadowclone.private.v0", "leak_terms": ["zzx"]}', "{", '{"schema": "redaction_terms.v1"}'):
                terms.write_text(body, encoding="utf-8")
                r = subprocess.run([sys.executable, str(repo / "tools" / "leak_check.py"), "--tracked"],
                                   capture_output=True, text=True, env=env)
                self.assertEqual(r.returncode, 2, body)
                self.assertNotIn("zzx", r.stdout + r.stderr)
            terms.unlink()
            r = subprocess.run([sys.executable, str(repo / "tools" / "leak_check.py"), "--tracked"],
                               capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0)
            self.assertIn("generic only", r.stdout + r.stderr)

    def test_i2_private_file_refused_by_path_even_with_empty_terms(self):
        if shutil.which("git") is None:
            self.skipTest("git not available")
        with tempfile.TemporaryDirectory() as d:
            repo, env = self._repo_copy(d)

            def git(*a):
                return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, env=env)

            git("init", "-q")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@localhost")
            git("config", "core.hooksPath", "tools/hooks")
            (repo / ".gitignore").write_text("/private/\n", encoding="utf-8")
            git("add", "-A")
            self.assertEqual(git("commit", "-q", "-m", "base").returncode, 0)
            (repo / "private").mkdir()
            (repo / "private" / "redaction-terms.json").write_text(
                '{"schema": "redaction_terms.v1", "terms": [], "installation": {"model_server": {"host": "h.example", "port": 1}}}',
                encoding="utf-8")
            git("add", "-f", "private/redaction-terms.json")
            self.assertNotEqual(git("commit", "-q", "-m", "leak").returncode, 0)
            git("reset", "-q")
            (repo / "sub").mkdir()
            (repo / "sub" / "x.private.json").write_text("{}", encoding="utf-8")
            git("add", "sub/x.private.json")
            self.assertEqual(git("commit", "-q", "--no-verify", "-m", "bypass").returncode, 0)
            r = subprocess.run([sys.executable, str(repo / "tools" / "leak_check.py"), "--range", "HEAD~1..HEAD"],
                               capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 1)
            self.assertIn("private file path", r.stdout)


class PrivatePathsVectorTests(unittest.TestCase):
    """Phase 3: one private-path rule (redaction.v1 private_paths) for every consumer."""

    def test_vector(self):
        vec = json.loads((VECTORS / "private_paths.v1.json").read_text(encoding="utf-8"))
        lc = _load("leak_check")
        for case in vec["cases"]:
            self.assertEqual(cc.is_private_path(case["path"]), case["private"], case["path"])
            self.assertEqual(lc.is_private_path(case["path"]), case["private"], case["path"])


class ProvenanceVectorTests(unittest.TestCase):
    """Phase 4: provenance claims (provenance.v1), same verdicts in both repos."""

    def setUp(self):
        self.vec = json.loads((VECTORS / "provenance.v1.json").read_text(encoding="utf-8"))
        self.mod = cc._load_shared_module(ROOT, "tools/provenance.py")
        self.now = self.mod.parse_stamp(self.vec["now"])

    def test_vector(self):
        for case in self.vec["cases"]:
            claims, problems = self.mod.parse_claims([case["line"]])
            if case.get("problem"):
                self.assertTrue(problems and not claims, case["name"])
                continue
            self.assertEqual(problems, [], case["name"])
            verdict = self.mod.judge(claims, self.vec["manifest"], self.now, None, cc.is_private_path)[0]
            self.assertEqual(verdict["status"], case["status"], case["name"])

    def test_fence_round_trip_and_cli(self):
        import hashlib
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "logs").mkdir()
            (root / "logs" / "run-1.md").write_text("finished\n", encoding="utf-8")
            digest = hashlib.sha256(b"finished\n").hexdigest()
            (root / "manifest.sha256").write_text(f"{digest}  logs/run-1.md\n", encoding="utf-8")
            claim = self.mod.make_claim("Run 1 finished", "logs/run-1.md", digest, "2026-12-01T10:00:00Z", run_id="TEST61")
            note = root / "handoff.md"
            note.write_text("# Handoff\n\n## Provenance\n\n" + self.mod.fence([claim]), encoding="utf-8")
            def run(*extra):
                return subprocess.run([sys.executable, str(ROOT / "tools" / "contracts_check.py"), "--provenance", str(note),
                                       "--manifest", str(root / "manifest.sha256"), "--now", "2026-12-04T22:00:00Z", *extra],
                                      capture_output=True, text=True, check=False)
            r = run("--notes-root", str(root))
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertNotIn("Run 1 finished", r.stdout)  # claim text is never printed
            (root / "logs" / "run-1.md").write_text("failed\n", encoding="utf-8")
            r = run("--notes-root", str(root))
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("file_mismatch", r.stdout)
            self.assertEqual(run().returncode, 0)  # without --notes-root only the manifest is compared
            note.write_text("```provenance\n{\"claim\": \"x\"}\n```\n", encoding="utf-8")
            self.assertEqual(run().returncode, 2)
            note.write_text("```provenance\n", encoding="utf-8")
            self.assertEqual(run().returncode, 2)

    def test_block_vector(self):
        for case in self.vec["blocks"]:
            lines, problems = self.mod.extract_blocks(case["text"])
            self.assertEqual(bool(problems), case["problem"], case["name"])
            if not case["problem"]:
                self.assertEqual(len(lines), case["lines"], case["name"])

    def test_contract_matches_module(self):
        self.assertEqual(cc.check_provenance_contract(cc.load_contract("provenance.v1.json", ROOT), ROOT), [])
        doc = cc.load_contract("provenance.v1.json", ROOT)
        doc["statuses"] = doc["statuses"][:-1]
        self.assertTrue(cc.check_provenance_contract(doc, ROOT))


if __name__ == "__main__":
    unittest.main()
