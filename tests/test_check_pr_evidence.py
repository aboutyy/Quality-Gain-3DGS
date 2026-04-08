import pathlib
import subprocess
import sys
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_pr_evidence.py"


VALID_BODY = """## Research Hypothesis
Quality-aware density regularization will improve PSNR on noisy inputs.

## Scope
Add the regularizer and update the evaluator.

## Linked Issue
Closes #12

## Experiment Evidence
run_id=20260408-001; ledger_row=7; config=configs/regularizer.yaml

## Expected Metric Movement
PSNR +0.5 dB on DTU scan 24.

## Scientific Meaning
This isolates whether the regularizer improves reconstruction quality instead of only speeding convergence.

## Checklist
- [x] Ledger updated
- [x] Decision log updated if claim changed
- [x] Evidence links included
"""


def run_script(body: str) -> subprocess.CompletedProcess:
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as handle:
        handle.write(body)
        temp_path = handle.name
    return subprocess.run(
        [sys.executable, str(SCRIPT), temp_path],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )


class CheckPrEvidenceTests(unittest.TestCase):
    def test_valid_body_passes(self) -> None:
        result = run_script(VALID_BODY)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PR evidence check passed", result.stdout)

    def test_missing_required_sections_fails(self) -> None:
        result = run_script(
            """## Research Hypothesis
Hypothesis text only.
"""
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing section: Scope", result.stdout)
        self.assertIn("Missing section: Linked Issue", result.stdout)
        self.assertIn("Missing section: Experiment Evidence", result.stdout)

    def test_empty_section_content_fails(self) -> None:
        body = VALID_BODY.replace(
            "## Scientific Meaning\nThis isolates whether the regularizer improves reconstruction quality instead of only speeding convergence.\n",
            "## Scientific Meaning\n\n",
        )
        result = run_script(body)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Section is empty: Scientific Meaning", result.stdout)

    def test_linked_issue_requires_reference_or_na(self) -> None:
        body = VALID_BODY.replace("Closes #12", "Will link later")
        result = run_script(body)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Linked Issue must contain", result.stdout)

    def test_placeholder_text_is_rejected(self) -> None:
        body = VALID_BODY.replace(
            "This isolates whether the regularizer improves reconstruction quality instead of only speeding convergence.",
            "TBD",
        )
        result = run_script(body)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Section contains placeholder text: Scientific Meaning", result.stdout)

    def test_linked_issue_does_not_false_positive_on_na_substrings(self) -> None:
        body = VALID_BODY.replace("Closes #12", "narrative pending")
        result = run_script(body)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Linked Issue must contain", result.stdout)

    def test_linked_issue_accepts_explicit_na(self) -> None:
        body = VALID_BODY.replace("Closes #12", "N/A - documentation-only clarification")
        result = run_script(body)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
