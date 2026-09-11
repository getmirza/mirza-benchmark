import unittest

from mirza_benchmark.core import report, validate


class BenchmarkTests(unittest.TestCase):
    def test_blocked_is_not_scored(self) -> None:
        cases = {
            "cases": [{"case_id": "c", "required_sections": ["title"], "gold_facts": []}]
        }
        runs = {
            "runs": [
                {"case_id": "c", "system": "x", "status": "blocked", "blocked_reason": "login"}
            ]
        }
        self.assertEqual(validate(cases, runs), [])
        row = report(cases, runs)[0]
        self.assertEqual(
            row,
            {"case_id": "c", "system": "x", "status": "blocked", "reason": "login"},
        )


    def test_completed_scores_are_separate(self) -> None:
        cases = {
            "cases": [
                {
                    "case_id": "c",
                    "required_sections": ["title", "goal"],
                    "gold_facts": [{"id": "f", "weight": 2, "requires_anchor": True}],
                }
            ]
        }
        runs = {
            "runs": [
                {
                    "case_id": "c",
                    "system": "x",
                    "status": "completed",
                    "sections_present": ["title"],
                    "facts": [{"id": "f", "status": "correct", "anchor_verified": True}],
                    "delivery": {"format": "markdown", "export_ready": True},
                }
            ]
        }
        row = report(cases, runs)[0]
        self.assertEqual(row["contract_score"], 0.5)
        self.assertEqual(row["fact_recall"], 1.0)
        self.assertEqual(row["grounding_score"], 1.0)
        self.assertEqual(row["delivery_score"], 1.0)
