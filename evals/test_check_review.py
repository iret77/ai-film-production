"""Offline production decisions. Synthetic bytes test identity, never visual quality."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class ProductionCheck(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.plan = self.root / "B7.json"
        self.plan.write_text(json.dumps({
            "1A": ["The parcel interrupts closure."],
            "1B": ["The doors reverse.", "The attendant jumps back."],
            "1C": ["The courier enters."],
        }))
        self.target = self.root / "asset"
        self.target.write_text("0-2 s: The courier runs into the lift.")
        self.ref = self.root / "anchor"
        self.ref.write_bytes(b"first")

    def invoke(self, *args, stdin=None, script="check_review.py"):
        return subprocess.run([sys.executable, str(SCRIPTS / script), *args],
                              input=stdin, text=True, capture_output=True, check=False)

    def start(self, stage="cut", *flags):
        self.args = [stage, self.plan, self.target, *flags]
        if stage == "cut" and "--take" not in flags:
            self.args.append("--master-only")
        result = self.invoke(*self.args, "--init")
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def review(self, record, status=0):
        result = self.invoke(*self.args, "--review", "-", stdin=json.dumps(record))
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stderr

    def filled(self, *args):
        data = self.start(*args)
        for key in data["checks"]:
            data["checks"][key] = ["clear", "F12-F24 the doors rebound"]
        return data

    def test_scopes_and_adjacent_edges(self):
        data = self.start("take", "--shots", "1B")
        self.assertIn("PENDING", self.review(data, 1))
        self.assertEqual([k for k in data["checks"] if k.startswith("action ")],
                         ["action 1B.1 The doors reverse.", "action 1B.2 The attendant jumps back."])
        self.assertEqual(sum(k.startswith("edge ") for k in data["checks"]), 2)
        self.review(self.filled("take", "--shots", "1A", "1B"))
        cut = self.filled()
        self.assertEqual(sum(k.startswith("join ") for k in cut["checks"]), 2)
        self.assertEqual(sum(k.startswith("action ") for k in cut["checks"]), 4)
        self.review(cut)

    def test_cut_cannot_skip_a_shot_and_take_cannot_reorder(self):
        for stage, flags in [("cut", []), ("cut", ["--master-only", "--shots", "1B"]),
                             ("take", ["--shots", "1A", "1C"]), ("prompt", ["--shots", "1B", "1A"])]:
            result = self.invoke(stage, self.plan, self.target, *flags, "--init")
            self.assertEqual(result.returncode, 2)

    def test_reject_and_pending_survive_together(self):
        data = self.filled()
        rows = data["checks"]
        rows[next(k for k in rows if k.startswith("audio"))] = ["pending", "no playback"]
        self.assertIn("PENDING audio", self.review(data, 1))
        rows["action 1B.2 The attendant jumps back."] = ["reject", "F72-F82 no reaction"]
        errors = self.review(data, 1)
        self.assertIn("REJECT action 1B.2", errors)
        self.assertIn("PENDING audio", errors)

    def test_specific_evidence_required_for_actions_and_joins(self):
        data = self.filled()
        key = "join 1A / 1B"
        for note in ["", "looks good", "F42-F42 no change", "2-1s backwards", "F2-F8 "]:
            data["checks"][key][1] = note
            self.assertIn("PENDING join", self.review(data, 1))
        data["checks"][key][1] = "1.25-1.6s parcel interrupts closure, doors reverse"
        self.review(data)

    def test_missing_extra_and_unknown_verdict_never_clear(self):
        data = self.filled()
        del data["checks"]["identity"]
        self.review(data, 2)
        data["checks"]["identity"] = ["final", "everyone agrees"]
        self.review(data, 2)
        data = self.filled()
        data["override"] = "passed with caveats"
        self.review(data, 2)
        duplicate = '{"checks": {}, ' + json.dumps(self.filled())[1:]
        self.assertEqual(self.invoke(*self.args, "--review", "-", stdin=duplicate).returncode, 2)

    def test_changed_bytes_plan_reference_or_stage_invalidate_evidence(self):
        data = self.filled("prompt", "--input", self.ref)
        self.review(data)
        for path in (self.plan, self.ref, self.target):
            original = path.read_bytes()
            path.write_bytes(original + b" ")
            self.review(data, 2)
            path.write_bytes(original)
        self.args[0] = "take"
        self.review(data, 2)
        self.args[0] = "prompt"
        self.args = self.args[:3]
        self.review(data, 2)

    def test_conflicting_reference_blocks_a_corrected_prompt(self):
        data = self.filled("prompt", "--input", self.ref)
        key = "input 1 anchor vs plan"
        self.assertIn(key, data["checks"])
        data["checks"][key] = ["reject", "The plate still contains the extra passenger."]
        record = self.root / "P02.json"
        record.write_text(json.dumps(data))
        result = self.invoke(*self.args, "--review", record)
        self.assertEqual(result.returncode, 1)
        self.assertIn("REJECT input 1 anchor", result.stderr)

    def test_cut_cannot_overrule_its_selected_takes(self):
        first = self.filled("take", "--shots", "1A,1B")
        first_file = self.root / "first.json"
        first_file.write_text(json.dumps(first))
        flags = ["--take", self.target, first_file]
        self.assertIn("No selected take review for 1C", self.review(self.filled("cut", *flags), 1))
        second = self.filled("take", "--shots", "1C")
        second_file = self.root / "second.json"
        flags.extend(["--take", self.target, second_file])
        for verdict in ("pending", "reject"):
            second["checks"]["action 1C.1 The courier enters."] = [verdict, "No visible entry"]
            second_file.write_text(json.dumps(second))
            self.assertIn(verdict.upper() + " second.json", self.review(self.filled("cut", *flags), 1))
        second_file.write_text(json.dumps(self.filled("take", "--shots", "1C")))
        cut = self.filled("cut", *flags)
        self.review(cut)
        second_file.write_text(json.dumps(second))
        self.review(cut, 2)

    def test_wrong_version_or_non_take_record_cannot_support_a_cut(self):
        record = self.root / "selection.json"
        for stage in ("prompt", "cut"):
            record.write_text(json.dumps(self.filled(stage)))
            self.review(self.filled("cut", "--take", self.target, record), 2)
        record.write_text(json.dumps(self.filled("take")))
        self.target.write_bytes(b"replaced")
        self.review(self.filled("cut", "--take", self.target, record), 2)

    def test_invalid_or_empty_inputs(self):
        for invalid in ['{}', '{"A":[]}', '{"A":[""]}', '{"A":["a"],"A":["b"]}', '[]']:
            self.plan.write_text(invalid)
            self.assertEqual(self.invoke("cut", self.plan, self.target, "--init").returncode, 2)

    def test_green_manual_entries_cannot_override_counted_failure(self):
        self.target.write_text("She steps back 3 metres.")
        self.assertIn("REJECT absolute measures", self.review(self.filled("prompt"), 1))

    def test_machine_counts_leave_meaning_open(self):
        result = self.invoke("--json", self.target, script="lint_prompt.py")
        data = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0)
        self.assertTrue(data["review_required"])
        self.assertNotIn("beats complete", data["lint_row"])
        self.assertNotIn("PASS", self.invoke(self.target, script="lint_prompt.py").stdout)
