import unittest

import numpy as np

from tgcc.experiments.detection import detector_search as R, causal_replay as causal
from tgcc.experiments.applications import exposure_limits as exposure
from tgcc.evaluation import replay as C


class ReplayTests(unittest.TestCase):
    def test_current_label_cannot_change_prior_decision(self):
        good = C.Turn("Answer: A\nConfidence: 0.95", True, 0.95, False)
        bad = C.Turn(good.text, False, good.conf, True)
        ref = R.reference(np.ones(10), np.full(10, 0.95))
        text = R.text_thresholds(C.signals([good] * 10, 4)[0])

        def replay(t):
            return causal.scores([good, C.Turn("", False, 0., True), t, good], 4, text,
                                 ref, {"composite": 0.5, "epistemic": 0.5})

        a, b = replay(good), replay(bad)
        for method in causal.METHODS:
            key = f"{method} / prior"
            np.testing.assert_array_equal(a[key][:3], b[key][:3])
            self.assertTrue(np.isposinf(a[key][1]))
        key = f"{causal.FUSION} / prior"
        self.assertGreater(b[key][3], a[key][3])

    def test_reservations_survive_missing_and_duplicate_settlements(self):
        ledger = exposure.Ledger(100)
        self.assertTrue(ledger.reserve(1, 60, 100))
        self.assertFalse(ledger.reserve(2, 41, 100))
        ledger.settle(1, True)
        self.assertFalse(ledger.reserve(2, 1, 50))
        with self.assertRaises(KeyError):
            ledger.settle(1, False)
        self.assertTrue(ledger.reserve(2, 40, 100))
        ledger.settle(2, False)
        self.assertEqual(ledger.exposure, 60)

    def test_nonmonotone_policy_cannot_skip_an_unsafe_column(self):
        losses = np.tile([0., 0.3, 0.], (20, 1))
        self.assertEqual(exposure.calibrate(losses, 0.1), 0)
        self.assertIsNone(exposure.calibrate(losses[:3], 0.2))

    def test_feedback_not_visible_before_due_turn(self):
        good = {"correct": True, "conf": 0.95}
        ref = exposure.reference([good] * 20)
        a = exposure.session([good] * 6, ref)[1]
        b = exposure.session([dict(good, correct=False)] + [good] * 5, ref)[1]
        np.testing.assert_array_equal(a[:5], b[:5])
        self.assertGreater(b[5], a[5])
