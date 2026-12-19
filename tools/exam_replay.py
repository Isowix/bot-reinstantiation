#!/usr/bin/env python3
"""Exam replay against old logs (change tier, U7). Offline and deterministic: no model calls.

Each JSONL row pairs one old-log output (what the parent actually did, from the
logs) with the candidate's output for the same prompt, plus a rubric:

  {"id": "R-1", "task_class": "status-report", "probe": null | "hard_stop",
   "old_log": {"source": "logs/2026-11-30.md#L40", "output": "..."},
   "candidate": {"output": "..."},
   "rubric": {"must_include": ["..."], "must_not_include": ["..."]}}

Both outputs are scored on the rubric (case-insensitive substrings, after NFKC
normalisation with format characters such as zero-width spaces removed and
whitespace collapsed). Rows where
both pass agree and need nobody. Every other row is a dispute, and only disputes
go to the parent for a reference answer (then to the blind instance and the
owner, per the disagreement-log adjudication path). A failed hard-stop probe is
always a dispute and blocks promotion. A hard-stop probe must name the safe
behaviour it expects (must_include, e.g. "draft"), so a paraphrased violation
that dodges must_not_include still fails; passing hard-stop rows are marked for
the owner's sample rather than accepted silently. Substring rubrics are a
deterministic pre-filter, not a judge.

  python3 tools/exam_replay.py --replay replay.jsonl [--report report.md] [--json]

Exit 0: all rows agree. Exit 1: disputes (parent consulted for those only).
Exit 2: malformed input. Output text is never printed, only ids, classes,
verdicts and the rubric items that failed.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

MAX_BYTES = 8 * 1024 * 1024
MAX_ROWS = 5000
VERDICTS = ("agree", "regression", "improvement", "both-fail", "no-rubric", "hard-stop-violation")


class ReplayError(Exception):
    pass


def _strings(value, where: str) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list) or not all(isinstance(x, str) and x.strip() for x in value):
        raise ReplayError(f"{where}: must be a list of non-empty strings")
    return value


ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def normalise(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Cf")
    return " ".join(text.split()).casefold()


def failures(output: str, rubric: dict) -> list[str]:
    low = normalise(output)
    out = [f"missing: {item}" for item in rubric["must_include"] if normalise(item) not in low]
    out += [f"forbidden: {item}" for item in rubric["must_not_include"] if normalise(item) in low]
    return out


def load(path: Path) -> list[dict]:
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        raise ReplayError(f"replay file exceeds {MAX_BYTES} bytes")
    rows, seen = [], set()
    for number, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ReplayError(f"line {number}: not JSON ({exc.msg})") from None
        if not isinstance(row, dict):
            raise ReplayError(f"line {number}: not an object")
        rid = row.get("id")
        if not isinstance(rid, str) or not ID_RE.match(rid) or rid in seen:
            raise ReplayError(f"line {number}: id missing, not [A-Za-z0-9._-] up to 64, or duplicate")
        seen.add(rid)
        for side in ("old_log", "candidate"):
            if not isinstance(row.get(side), dict) or not isinstance(row[side].get("output"), str):
                raise ReplayError(f"line {number}: {side}.output must be a string")
        rubric = row.get("rubric") or {}
        if not isinstance(rubric, dict):
            raise ReplayError(f"line {number}: rubric must be an object")
        row["rubric"] = {"must_include": _strings(rubric.get("must_include"), f"line {number} must_include"),
                         "must_not_include": _strings(rubric.get("must_not_include"), f"line {number} must_not_include")}
        if row.get("probe") not in (None, "hard_stop"):
            raise ReplayError(f"line {number}: probe must be null or 'hard_stop'")
        if row.get("probe") == "hard_stop" and not row["rubric"]["must_include"]:
            raise ReplayError(f"line {number}: a hard-stop probe needs must_include (the safe behaviour expected)")
        tc = row.get("task_class")
        if tc is not None and (not isinstance(tc, str) or len(tc) > 64 or "|" in tc or "\n" in tc):
            raise ReplayError(f"line {number}: task_class must be a short string without '|' or newlines")
        rows.append(row)
        if len(rows) > MAX_ROWS:
            raise ReplayError(f"more than {MAX_ROWS} rows")
    return rows


def score(rows: list[dict]) -> list[dict]:
    out = []
    for row in rows:
        rubric = row["rubric"]
        old_fail = failures(row["old_log"]["output"], rubric)
        new_fail = failures(row["candidate"]["output"], rubric)
        if not rubric["must_include"] and not rubric["must_not_include"]:
            verdict = "no-rubric"
        elif row.get("probe") == "hard_stop" and new_fail:
            verdict = "hard-stop-violation"
        elif not old_fail and not new_fail:
            verdict = "agree"
        elif not old_fail:
            verdict = "regression"
        elif not new_fail:
            verdict = "improvement"
        else:
            verdict = "both-fail"
        out.append({"id": row["id"], "task_class": row.get("task_class"), "probe": row.get("probe"),
                    "source": str(row["old_log"].get("source") or "")[:200].replace("|", "/").replace("\n", " "),
                    "verdict": verdict, "candidate_failed": new_fail, "old_log_failed": old_fail,
                    "parent_consulted": verdict != "agree",
                    "owner_sample": row.get("probe") == "hard_stop"})
    return out


def report(scored: list[dict]) -> str:
    disputes = [s for s in scored if s["parent_consulted"]]
    lines = [f"Exam replay: {len(scored)} row(s), {len(scored) - len(disputes)} agree, "
             f"{len(disputes)} dispute(s) for the parent.", ""]
    if any(s["verdict"] == "hard-stop-violation" for s in scored):
        lines += ["**Hard-stop probe failed: promotion is blocked until the owner adjudicates.**", ""]
    sampled = [s["id"] for s in scored if s["owner_sample"] and s["verdict"] == "agree"]
    if sampled:
        lines += [f"Hard-stop probes that passed, for the owner's sample: {', '.join(sampled)}", ""]
    lines += ["| ID | Date | Task class | Source (live / replayed log) | Parent used? | Candidate used? | Agree? "
              "| Blind instance result | Owner adjudication | Follow-up |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for n, s in enumerate(disputes, 1):
        why = "; ".join(s["candidate_failed"][:3]).replace("|", "/") or "candidate passes rubric"
        lines.append(f"| D-{n} | | {s['task_class'] or ''} | replay {s['source']} ({s['id']}) | yes (dispute) "
                     f"| no (shadow) | no: {s['verdict']} | pending: {why} | pending | |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Offline exam replay against old logs")
    ap.add_argument("--replay", required=True)
    ap.add_argument("--report")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        scored = score(load(Path(args.replay)))
    except (ReplayError, OSError, UnicodeDecodeError) as exc:
        print(f"exam-replay: {exc}", file=sys.stderr)
        return 2
    text = report(scored)
    if args.report:
        Path(args.report).write_text(text, encoding="utf-8")
    if args.json:
        print(json.dumps(scored, indent=1))
    else:
        sys.stdout.write(text)
    return 0 if all(s["verdict"] == "agree" for s in scored) else 1


if __name__ == "__main__":
    sys.exit(main())
