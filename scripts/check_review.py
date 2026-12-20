#!/usr/bin/env python3
"""Check the B7 evidence record for one production prompt, take or cut.

Create an empty record with --init. Fill each [verdict, observation] in place,
then repeat the command with --review FILE instead. An initialized record is
pending. Only a checked record can return 0 (complete, no blockers). Exit 1
for an open or failed check, 2 for invalid or stale input. No media analysis,
approval or permission to spend. See production-bible.md B7.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from lint_prompt import lint, strip_fences


PREFLIGHT = (
    "inputs: roles, position, state and direction vs plan",
    "beats: event, time, handling risk and rescue",
    "reading: lint findings, contradictions and ending",
    "scope: method and settings, writing only or verified B5 spend",
)
PICTURE = (
    "source: selected IDs, approved method and settings",
    "identity",
    "continuity: geography, contact, light and extras",
    "timing",
    "camera",
    "audio: listening or verified absence of a track",
    "style: Verify line",
)
KEEP = "preservation: B4b comparison or first attempt"
# Require a locatable observation for every action and cut. Frame numbers are
# absolute in the submitted file. Seconds allow variable-frame-rate sources.
SPAN = re.compile(r"^(?:F([0-9]+)-F([0-9]+)|([0-9]+(?:\.[0-9]+)?)-([0-9]+(?:\.[0-9]+)?)s)\s+\S")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate key: " + key)
        result[key] = value
    return result


def read_json(path):
    text = sys.stdin.read() if path == Path("-") else path.read_text(encoding="utf-8-sig")
    data = json.loads(text, object_pairs_hook=unique)
    if not isinstance(data, dict) or not data:
        raise ValueError(f"{path.name} must be a nonempty object")
    return data


def digest(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty file: {path}")
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(chunk)
    return [path.name, sha.hexdigest()]


def template(stage, plan, shots, files, music_bleed=False):
    order = list(plan)
    if not isinstance(shots, list) or not shots or shots[0] not in order:
        raise ValueError("Expected shot IDs from B7")
    first = order.index(shots[0])
    if order[first:first + len(shots)] != shots:
        raise ValueError("Use consecutive shot IDs in plan order")
    checks = list(PREFLIGHT if stage == "prompt" else PICTURE)
    checks.append(KEEP)
    for index, (name, _) in enumerate(files[2:], 1):
        checks.append(f"input {index} {name} vs plan")
    for shot in shots:
        for number, beat in enumerate(plan[shot], 1):
            checks.append(f"action {shot}.{number} {beat}")
    for left, right in zip(order, order[1:]):
        if left in shots and right in shots:
            checks.append(f"join {left} / {right}")
        elif left in shots or right in shots:
            checks.append(f"edge {left} / {right} vs plan")
    if len(set(checks)) != len(checks):
        raise ValueError("Ambiguous shot labels in B7")
    return {
        "stage": stage,
        "shots": shots,
        "files": files,
        "music_bleed": music_bleed,
        "checks": {key: ["pending", ""] for key in checks},
    }


def located(note):
    match = SPAN.match(note)
    if not match:
        return False
    start, end = [float(v) for v in match.groups() if v is not None]
    return start < end


def check(expected, record):
    if (record.keys() != expected.keys()
            or any(record[key] != expected[key] for key in expected if key != "checks")):
        raise ValueError("Wrong scope or changed file. Review this version from scratch.")
    rows = record["checks"]
    if not isinstance(rows, dict) or rows.keys() != expected["checks"].keys():
        raise ValueError("Missing or unexpected check. Keep all generated keys.")
    rejected, pending = [], []
    for key, row in rows.items():
        if not (isinstance(row, list) and len(row) == 2 and all(isinstance(s, str) for s in row)):
            raise ValueError("Expected [verdict, observation] for " + key)
        verdict, note = row
        if verdict == "reject":
            rejected.append(key)
        elif verdict == "pending":
            pending.append(key)
        elif verdict != "clear":
            raise ValueError("Unknown verdict for " + key)
        elif not note.strip():
            pending.append(key + " (missing observation)")
        elif (record["stage"] != "prompt" and key.startswith(("action ", "join "))
              and not located(note.strip())):
            pending.append(key + " (give F12-F24 or 0.5-1.0s and an observation)")
    return rejected, pending


def check_takes(plan, expected, pairs, rejected, pending):
    """Recompute the selected sources' decisions independently of the cut."""
    covered = set()
    for (_, path), (source, _) in zip(pairs, expected["takes"]):
        record = read_json(path)
        files = record.get("files")
        if (not isinstance(files, list) or files[:2] != [expected["files"][0], source]
                or any(not isinstance(item, list) or len(item) != 2 for item in files)):
            raise ValueError(f"{path.name}: wrong plan or changed take")
        shots = record.get("shots")
        failed, open_rows = check(template("take", plan, shots, files), record)
        rejected.extend(f"{path.name}: {key}" for key in failed)
        pending.extend(f"{path.name}: {key}" for key in open_rows)
        covered.update(shots)
    for shot in plan.keys() - covered:
        pending.append("No selected take review for " + shot)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("prompt", "take", "cut"))
    parser.add_argument("plan", type=Path, help='ordered B7 JSON, e.g. {"1A":["she resumes typing"]}')
    parser.add_argument("target", type=Path, help="exact submitted prompt body or media file")
    parser.add_argument("--shots", nargs="+", help="contiguous B7 IDs, default all")
    parser.add_argument("--input", type=Path, action="append", default=[],
                        help="additional asset or settings file, repeat in order")
    sources = parser.add_mutually_exclusive_group()
    sources.add_argument("--take", nargs=2, type=Path, action="append", metavar=("SOURCE", "RECORD"),
                         help="cut from local takes: repeat for each used source and its review")
    sources.add_argument("--master-only", action="store_true",
                         help="standalone export supplied without any local source takes")
    parser.add_argument("--music-bleed", action="store_true", help="documented prompt escalation only")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--init", action="store_true", help="print pending JSON to stdout")
    group.add_argument("--review", type=Path, help="check the completed record, or - for stdin")
    args = parser.parse_args()
    if args.music_bleed and args.stage != "prompt":
        parser.error("--music-bleed only applies to prompts")
    if args.stage == "cut" and args.shots:
        parser.error("A cut requires the entire plan")
    if args.stage == "cut" and not (args.take or args.master_only):
        parser.error("Supply --take SOURCE RECORD for each selection. "
                     "Use --master-only only for a standalone export without source takes.")
    if args.stage != "cut" and (args.take or args.master_only):
        parser.error("--take and --master-only only apply to a cut")
    try:
        plan = read_json(args.plan)
        for shot, beats in plan.items():
            if (not shot.strip() or "," in shot or not isinstance(beats, list) or not beats
                    or any(not isinstance(beat, str) or not beat.strip() for beat in beats)):
                raise ValueError("B7 needs ordered shot IDs, each with a list of obligations")
        shots = list(plan)
        if args.shots:
            shots = [part for item in args.shots for part in item.split(",")]
        files = [digest(path) for path in [args.plan, args.target, *args.input]]
        expected = template(args.stage, plan, shots, files, args.music_bleed)
        if args.take:
            expected["takes"] = [[digest(source), digest(path)] for source, path in args.take]
        if args.master_only:
            expected["master_only"] = True
        if args.init:
            print(json.dumps(expected, ensure_ascii=False, indent=2))
            return 0
        rejected, pending = check(expected, read_json(args.review))
        if args.take:
            check_takes(plan, expected, args.take, rejected, pending)
        if args.stage == "prompt":
            body = args.target.read_text(encoding="utf-8-sig")
            if not strip_fences(body):
                raise ValueError("Empty prompt")
            rejected.extend(lint(body, music_bleed=args.music_bleed)["fails"])
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for label, rows in [("REJECT", rejected), ("PENDING", pending)]:
        for row in rows:
            print(f"{label} {row}", file=sys.stderr)
    if rejected or pending:
        return 1
    print(f"{args.stage}: record complete. Verify evidence and director authority separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
