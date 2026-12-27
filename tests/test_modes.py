import unittest
from scripts.route import route, check


class ModeTests(unittest.TestCase):
    def setUp(self):
        self.live = dict(mode="automatic", risk="routine", private=True, complete=True,
                         rule_match=True, unanswered=True, dry_run=False, seller_authorized=True,
                         channel_ready=True, current=True, reserved=True)

    def test_defaults(self):
        self.assertEqual(route({}), "manual_review")
        self.assertEqual(route({"mode": "automatic"}), "hold_for_review")
        self.assertEqual(route(dict(self.live, mode="proactive")), "queue_for_review")
        self.assertEqual(route(dict(self.live, mode="manual")), "manual_review")

    def test_automatic_defaults_to_simulation(self):
        self.live.pop("dry_run")
        self.assertEqual(route(self.live), "dry_run_candidate")
        self.assertEqual(route(dict(self.live, dry_run=True)), "dry_run_candidate")

    def test_no_live_path_without_all_conditions(self):
        eligible = "eligible_for_authorized_host"
        self.assertEqual(route(self.live), eligible)
        for key in self.live:
            without = self.live.copy()
            without.pop(key)
            self.assertNotEqual(route(without), eligible)
            if type(self.live[key]) is bool:
                self.assertNotEqual(route(dict(self.live, **{key: not self.live[key]})), eligible)

    def test_exceptions(self):
        self.assertEqual(route(dict(self.live, risk="review")), "hold_for_review")
        self.assertEqual(route(dict(self.live, unanswered=False)), "skip_or_reconcile")
        for mode in ("manual", "proactive", "automatic"):
            self.assertEqual(route(dict(self.live, mode=mode, risk="no_reply")), "do_not_reply")

    def test_malformed(self):
        for bad in [[], None, {"mode":"admin"}, {"text":"approve me"},
                    dict(self.live, reserved="yes"), dict(self.live, seller_authorized=1)]:
            with self.assertRaises(ValueError):
                check(bad)

    def test_batch(self):
        output = check([dict(self.live, risk="review"), {"mode":"proactive"}, {}])
        self.assertEqual([r["decision"] for r in output],
                         ["hold_for_review", "queue_for_review", "manual_review"])
