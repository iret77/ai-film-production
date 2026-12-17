"""Offline contract of the wording check. Run from the repository root."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_revision.py"


class RevisionCheck(unittest.TestCase):
    def compare(self, old, new, *passages):
        with tempfile.TemporaryDirectory() as directory:
            source, candidate = [Path(directory) / name for name in ("P01", "P02")]
            source.write_text(old, encoding="utf-8-sig")
            candidate.write_text(new, encoding="utf-8")
            flags = [part for passage in passages for part in ("--keep", passage)]
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(source), str(candidate), *flags],
                capture_output=True, text=True, encoding="utf-8", check=False,
            )

    def test_allowed_edit_around_working_lines(self):
        result = self.compare("Grey van. She runs. He waves.",
                              "Red van. She\nruns.  He waves.", "She runs.", "He waves.")
        self.assertEqual(result.returncode, 0)
        self.assertIn("+Red van.", result.stdout)

    def test_one_response_missing(self):
        result = self.compare("She runs. He waves.", "She runs. He waits.",
                              "She runs.", "He waves.")
        self.assertEqual(result.returncode, 1)
        self.assertIn("He waves.", result.stderr)

    def test_no_partial_words_or_pattern_matching(self):
        for old, new in (("turn", "return"), ("rest", "resting"), ("A+B", "AAAB"),
                         ("Wait. Wait.", "Wait.")):
            with self.subTest(old=old):
                result = self.compare(old, new, old.split()[0])
                self.assertEqual(result.returncode, 1)

    def test_bad_evidence_is_an_input_error(self):
        for new, passage in (("He waves.", ""), ("He waves.", "He smiles."),
                             (" ", "He waves.")):
            with self.subTest(new=new, passage=passage):
                self.assertEqual(self.compare("He waves.", new, passage).returncode, 2)

    def test_verbatim_words_alone_never_certify_the_result(self):
        result = self.compare("She runs.", "She runs. She stays still.", "She runs.")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Review context", result.stdout)
