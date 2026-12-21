"""Run from the repository root with python3 -m unittest discover -s lab -v."""

import unittest
from dataclasses import replace

from trace_lab import CAUTIOUS, FIRST, NEXT, RAISED, RISKY, TRUTH, CaseBook, outcome, score


class CaseTests(unittest.TestCase):
    def setUp(self):
        self.book = CaseBook()
        self.book.receive(FIRST)

    def test_retry_keeps_two_observations_and_one_alert(self):
        self.assertEqual(self.book.receive(FIRST), "C-04")
        self.assertEqual(self.book.attempts[("lab", "A-17")], 2)
        self.assertEqual(self.book.cases, {"C-04": [FIRST]})
        self.assertEqual(self.book.cases["C-04"][0].evidence, ("E-1", "N-9"))

    def test_distinct_observation_survives_grouping(self):
        self.assertEqual(self.book.receive(NEXT), "C-04")
        self.assertEqual(self.book.cases["C-04"], [FIRST, NEXT])

    def test_higher_urgency_does_not_hide_in_previous_case(self):
        self.assertEqual(self.book.receive(RAISED), "C-05")
        self.assertEqual(self.book.receive(FIRST), "C-04")

    def test_changed_evidence_on_same_id_requires_review(self):
        with self.assertRaises(ValueError):
            self.book.receive(replace(FIRST, evidence=("E-99",)))

    def test_unrelated_source_or_asset_remains_separate(self):
        self.assertEqual(self.book.receive(replace(FIRST, source="other")), "C-05")
        self.assertEqual(self.book.receive(replace(NEXT, device="Birch")), "C-06")


class ReceiptTests(unittest.TestCase):
    def test_rejected_or_partial_receipt_cannot_verify(self):
        for accepted, affected, failures in [(True, 0, 0), (True, 1, 1), (False, 1, 0), (True, 2, 0)]:
            with self.subTest(result=(accepted, affected, failures)):
                self.assertEqual(outcome(accepted=accepted, affected=affected,
                                         failures=failures, fresh_confirmation=True),
                                 "dispatch unverified")

    def test_dispatch_is_only_an_intermediate_state(self):
        args = dict(accepted=True, affected=1, failures=0)
        self.assertEqual(outcome(**args), "pending verification")
        self.assertEqual(outcome(**args, fresh_confirmation=False), "follow-up required")
        self.assertEqual(outcome(**args, fresh_confirmation=True), "verified")


class ScoreTests(unittest.TestCase):
    def test_equal_accuracy_different_misses(self):
        self.assertEqual(score(TRUTH, CAUTIOUS), (7, 8, 0, 2, 0))
        self.assertEqual(score(TRUTH, RISKY), (7, 8, 1, 2, 1))

    def test_missed_escalation_is_distinct_from_closure(self):
        self.assertEqual(score(["escalate"], ["contained"]), (0, 1, 1, 1, 0))
        self.assertEqual(score(["contained"], ["admin"]), (0, 1, 0, 0, 1))

    def test_bad_input_is_rejected(self):
        for truth, guesses in [([], []), (["admin"], []), (["admin"], ["unsure"])]:
            with self.assertRaises(ValueError):
                score(truth, guesses)


if __name__ == "__main__":
    unittest.main()
