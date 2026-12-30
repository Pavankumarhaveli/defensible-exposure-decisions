import copy
from itertools import product
import unittest

from replay import DEMO, at, comparison, delivered, intervals, measures, series, trace, variants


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
        self.assertEqual(report["outcome"], "escalate")
        self.assertEqual(report["alerts"], ["A@7/c1"])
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


    def test_recipient_has_equal_total_and_different_minutes(self):
        rows = list(trace(self.data))
        report = comparison(self.data)
        self.assertEqual((report["clear"], report["unsupported"], report["waiting"],
                          report["disagreement"]), (40, 9, 9, 18))
        mismatch = [r["minute"] for r in rows if r["recipient"] != r["record"]]
        self.assertEqual(mismatch, list(range(20, 29)) + list(range(40, 49)))
        self.assertEqual((rows[27]["record"], rows[27]["desk"], rows[27]["bulletin"]),
                         (False, False, "DD-017"))

    def test_decomposition(self):
        rows = list(trace(self.data))
        self.assertEqual(sum(r["recipient"] and r["desk"] and not r["record"] for r in rows), 5)
        self.assertEqual(sum(r["recipient"] and not r["desk"] and not r["record"] for r in rows), 4)
        self.assertEqual(sum(r["record"] and not r["desk"] and not r["recipient"] for r in rows), 2)
        self.assertEqual(sum(r["record"] and r["desk"] and not r["recipient"] for r in rows), 7)

    def test_control_variants(self):
        results = []
        for _, case in variants(self.data):
            m = comparison(case)
            results.append((measures(case)["reconstructed_support"], m["clear"],
                            m["unsupported"], m["waiting"], m["stale_members_while_both_clear"]))
        self.assertEqual(results, [(40,40,9,9,0), (40,43,5,2,0), (40,38,0,2,0), (60,40,0,20,9)])

    def test_stale_member_despite_historical_support(self):
        self.last["effective"] = 20
        self.assertEqual([r["minute"] for r in trace(self.data) if r["wrong_members"]],
                         list(range(20,29)))

    def test_known_positive_and_other_unresolved_member(self):
        self.facts[0]["state"] = "affected"
        report = at(self.data, 25)
        self.assertEqual(report["outcome"], "affected")
        self.assertEqual(report["members"]["R2@8/c2"], "unresolved")

    def test_disputed_scope_cannot_assign_affected_service(self):
        self.facts[2]["state"] = "affected"
        self.roster.append(dict(self.roster[0], effective=20, received=25))
        report = at(self.data, 26)
        self.assertFalse(report["scope_complete"])
        self.assertEqual(report["outcome"], "escalate")
        self.assertEqual(report["alerts"], ["R1@7/c1"])
        self.assertEqual(comparison(self.data)["unknown_scope"], 40)

    def test_delivery_is_independent(self):
        self.data["bulletins"][1]["delivered"] = None
        self.assertEqual(delivered(self.data, 38)["id"], "DD-017")
        self.assertEqual(comparison(self.data)["unsupported"], 20)
        self.assertEqual(measures(self.data)["desk_support"], 43)

    def test_late_old_delivery_never_wins(self):
        self.data["bulletins"][1]["delivered"] = 52
        self.assertEqual(delivered(self.data, 55)["id"], "DD-018")

    def test_latest_expiry_does_not_revive_prior_bulletin(self):
        self.data["bulletins"][-1]["until"] = 50
        self.assertIsNone(delivered(self.data, 50))

    def test_exclusion_requires_a_reason(self):
        self.last["reason"] = ""
        self.assertEqual(at(self.data, 45)["outcome"], "hold")

    def test_all_121_delivery_delay_pairs(self):
        # Independent arithmetic oracle with two delivery delays from 0 to 10.
        matching_totals = []
        for correction, replacement in product(range(11), repeat=2):
            self.data["bulletins"][1]["delivered"] = 25 + correction
            self.data["bulletins"][2]["delivered"] = 42 + replacement
            m = comparison(self.data)
            self.assertEqual(m["unsupported"], 5 + correction)
            self.assertEqual(m["waiting"], 2 + replacement)
            self.assertEqual(m["clear"], 43 + correction - replacement)
            self.assertEqual(m["disagreement"], 7 + correction + replacement)
            if m["clear"] == 40:
                matching_totals.append(m["disagreement"])
        self.assertEqual(matching_totals, [10, 12, 14, 16, 18, 20, 22, 24])

    def test_publication_records_have_valid_order_and_membership(self):
        for notice in self.data["bulletins"]:
            self.assertLessEqual(notice["effective"], notice["issued"])
            self.assertLessEqual(notice["issued"], notice["delivered"])
            desk = at(self.data, notice["issued"], as_of=notice["issued"])
            self.assertEqual(set(desk["members"]), set(notice["eligible"]))
            self.assertEqual(desk["outcome"] == "supported", notice["status"] == "clear")


if __name__ == "__main__":
    unittest.main()
