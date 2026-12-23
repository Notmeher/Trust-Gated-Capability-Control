import unittest

import numpy as np

from tgcc.final import method as M


class FinalMethodTests(unittest.TestCase):
    def test_statistic_uses_only_labels_old_enough(self):
        y = np.array([1.0, 0.0, 1.0, 1.0])
        out = M.causal(lambda y, c: np.cumsum(1 - y), y, y, delay=2)
        np.testing.assert_array_equal(out, [-np.inf, -np.inf, 0.0, 1.0])
        with self.assertRaises(ValueError):
            M.causal(lambda y, c: y, y, y, delay=0)

    def test_calibrate_meets_the_corrected_bound_with_the_smallest_threshold(self):
        sessions = [(np.arange(10.0), np.ones(10, bool))] * 39
        h = M.calibrate(sessions, 0.2)
        self.assertEqual(h, 8.0)   # 39 * 0.1 + 1 <= 0.2 * 40, whereas h = 7 gives 8.8 > 8
        self.assertIsNone(M.calibrate([(np.arange(10.0), np.zeros(10, bool))] * 39, 0.2))

    def test_an_extra_error_never_lowers_evidence(self):
        ref = M.fit_reference(np.ones(50), np.full(50, 0.9))
        y, c = np.ones(12), np.full(12, 0.9)
        worse = y.copy()
        worse[4] = 0.0
        a = M.accumulate(M.log_evidence_values(y, c, ref))
        b = M.accumulate(M.log_evidence_values(worse, c, ref))
        self.assertTrue((b >= a).all() and b[4] > a[4])


if __name__ == "__main__":
    unittest.main()
