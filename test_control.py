import unittest
import numpy as np
import nv_control as nv


class PulseTests(unittest.TestCase):
    def test_threshold(self):
        with self.assertRaises(ValueError):
            nv.erc_time(1, 1.99)
        self.assertAlmostEqual(nv.erc_time(1, 2), 1/(2*np.sqrt(2)))

    def test_hermitian_and_norm(self):
        h = nv.hamiltonian(1, 3, .7, .4)
        np.testing.assert_allclose(h, h.conj().T)
        p = nv.probabilities(np.linspace(0, 2, 99), 1, 3, .7, .4)
        np.testing.assert_allclose(p.sum(axis=1), 1, atol=1e-12)

    def test_analytic_curve(self):
        t = np.linspace(0, 1, 101)
        for b in [-1, 0, 1, 2]:
            numeric = 1 - nv.probabilities(t, b, 3)[:, 0]
            np.testing.assert_allclose(numeric, nv.transfer(t, b, 3), atol=1e-12)

    def test_complete_transfer(self):
        for drive in [2, 2.1, 3, 5]:
            for phase in [0, .83]:
                p = nv.probabilities(nv.erc_time(1, drive), 1, drive, phase=phase)
                np.testing.assert_allclose(p, [0, .5, .5], atol=1e-12)

    def test_selective_weak_drive(self):
        p = nv.probabilities(np.sqrt(2)/.02, 1, .01, 1)
        self.assertGreater(p[1], .9999)

    def test_scan(self):
        t, s = nv.robust_scan(spread=0)
        self.assertAlmostEqual(t[s.argmax()], nv.erc_time(1, 3))
        t, s = nv.robust_scan()
        self.assertGreater(s.max(), s[len(t)//2])


if __name__ == '__main__':
    unittest.main()

