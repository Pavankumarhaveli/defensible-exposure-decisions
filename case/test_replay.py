import copy
import unittest

from replay import DEMO, at, intervals, measures, series


class CollectionsCase(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(DEMO)
        self.facts = self.data["evidence"]
        self.roster = self.data["roster"]
        self.last = self.facts[-1]

    def test_reconstruction(self):
        self.assertEqual(list(intervals(series(self.data))),
                         [(0, 20, "supported"), (20, 40, "hold"), (40, 60, "supported")])

    def test_desk(self):
        self.assertEqual(list(intervals(series(self.data, True))),
                         [(0, 25, "supported"), (25, 42, "hold"), (42, 60, "supported")])
        self.assertEqual(measures(self.data), dict(reconstructed_support=40, desk_support=43,
                         unsupported_desk_minutes=5, delayed_resumption_minutes=2))

    def test_equal_counts_hide_swap(self):
        answer = at(self.data, 25, as_of=25)
        self.assertEqual(sum(f["received"] <= 25 for f in self.facts), answer["eligible"])
        self.assertEqual(answer["matched"], 2)
        self.assertEqual(answer["members"]["R2@8/c2"], "unresolved")

    def test_real_historical_evidence_does_not_backdate_receipt(self):
        self.last["effective"] = 20
        self.assertEqual(measures(self.data)["reconstructed_support"], 60)
        self.assertEqual(measures(self.data)["desk_support"], 43)

    def test_no_scope_or_empty_scope(self):
        for roster in [[], [dict(self.roster[0], eligible=[])]]:
            self.assertEqual(at(dict(self.data, roster=roster), 10)["outcome"], "hold")

    def test_incomplete_feed(self):
        self.roster[-1]["complete"] = False
        self.assertEqual(at(self.data, 48)["outcome"], "hold")

    def test_expired_revision_does_not_restore_stale_roster(self):
        self.roster[-1]["until"] = 45
        self.assertEqual(at(self.data, 45)["outcome"], "hold")

    def test_positive_survives_missing_coverage(self):
        self.facts[0]["state"] = "affected"
        self.roster[-1]["complete"] = False
        report = at(self.data, 25)
        self.assertEqual(report["outcome"], "affected")
        self.assertEqual(report["members"]["R2@8/c2"], "unresolved")
        self.assertFalse(report["scope_complete"])

    def test_contradiction_survives_duplicate_votes(self):
        self.facts.extend([self.last, self.last, dict(self.last, state="affected")])
        self.assertEqual(at(self.data, 42)["outcome"], "escalate")

    def test_correction_is_distinct(self):
        self.last["state"] = "fixed"
        self.assertEqual(at(self.data, 42)["outcome"], "remediated/mixed")

    def test_config_or_condition_mismatch(self):
        for field, value in [("key", "R2@8/c3"), ("condition", "F-18")]:
            changed = copy.deepcopy(self.data)
            changed["evidence"][-1][field] = value
            self.assertEqual(at(changed, 42)["outcome"], "hold")

    def test_half_open_evidence_interval(self):
        self.last["until"] = 44
        self.assertEqual(at(self.data, 43)["outcome"], "supported")
        self.assertEqual(at(self.data, 44)["outcome"], "hold")

    def test_old_late_roster_cannot_reverse_change(self):
        self.roster.append(dict(self.roster[0], effective=5, received=26))
        self.assertEqual(at(self.data, 27, as_of=27)["matched"], 2)

    def test_tied_or_duplicate_membership(self):
        self.roster.append(dict(self.roster[-1]))
        self.assertEqual(at(self.data, 45)["outcome"], "hold")
        self.roster.pop()
        self.roster[-1]["eligible"].append("A@7/c1")
        self.assertEqual(at(self.data, 45)["outcome"], "hold")


if __name__ == "__main__":
    unittest.main()
