"""Single rectangular NV pulses. Frequencies in cycles/us, times in us."""
import numpy as np


def erc_time(b, drive):
    """First complete transfer for a carrier at D (Eq. 9)."""
    if drive <= 0 or drive < 2 * abs(b):
        raise ValueError("Require positive drive >= 2 |b|")
    return np.arccos(-(2 * b / drive)**2) / (2*np.pi*np.hypot(b, drive/2))


def hamiltonian(b, drive, offset=0.0, phase=0.0):
    """H/hbar in rad/us, basis (0, symmetric, antisymmetric). Offset = carrier - D."""
    g = drive * np.exp(1j * phase) / 2
    return 2*np.pi*np.array([[0, g.conjugate(), 0],
                             [g, -offset, b],
                             [0, b, -offset]], dtype=complex)


def state(t, b, drive, offset=0.0, phase=0.0):
    """Evolve |0> by Hermitian eigendecomposition, for scalar or array t."""
    w, v = np.linalg.eigh(hamiltonian(b, drive, offset, phase))
    phases = np.exp(-1j * np.asarray(t)[..., None] * w)
    return (phases * v[0].conj()) @ v.T


def probabilities(*args, **kwargs):
    """Return P0, P+1, P-1 in the physical spin basis."""
    z, s, a = np.moveaxis(state(*args, **kwargs), -1, 0)
    return np.stack([abs(z)**2, abs(s+a)**2/2, abs(s-a)**2/2], axis=-1)


def transfer(t, b, drive):
    """Analytic probability outside |0> at carrier D. Requires nonzero drive."""
    r = np.hypot(b, drive/2)
    return 1 - ((b**2 + (drive/2)**2*np.cos(2*np.pi*r*t))/r**2)**2


def robust_scan(b=1., drive=3., spread=.05, steps=4001):
    """Optimize average DQ population over a fixed uniform amplitude grid."""
    t0 = erc_time(b, drive)
    if not 0 <= spread < 1 or steps < 3 or steps % 2 == 0:
        raise ValueError("Use 0 <= spread < 1 and an odd number of steps >= 3")
    times = t0 * np.linspace(.8, 1.2, steps)
    amplitudes = drive * np.linspace(1-spread, 1+spread, 101)
    scores = transfer(times[:, None], b, amplitudes).mean(axis=1)
    return times, scores


if __name__ == "__main__":
    times, scores = robust_scan()
    for name, i in [('Analytic', len(times)//2), ('Grid optimum', scores.argmax())]:
        print(f"{name}: {times[i]*1000:.3f} ns, mean transfer {scores[i]:.8f}")
    for label, t, offset in [('Selective pi', np.sqrt(2)/6, 1),
                             ('NV-ERC', erc_time(1, 3), 0)]:
        print(label, 'P(0,+1,-1)', probabilities(t, 1, 3, offset))

