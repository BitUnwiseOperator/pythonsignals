import unittest

import numpy as np

from signals import Component, Signal


class ComponentTests(unittest.TestCase):
    def test_phase_is_radians_and_not_wrapped(self):
        component = Component(freq=2, func=np.sin)
        ts = np.array([0, 0.25, 0.5, 1.0])
        np.testing.assert_allclose(
            component.phase(ts), [0, np.pi, 2 * np.pi, 4 * np.pi]
        )

    def test_phase_ignores_amp_and_offset(self):
        ts = np.array([0, 0.1, 0.7])
        plain = Component(freq=3, func=np.sin)
        shifted = Component(freq=3, func=np.sin, amp=5, offset=2)
        np.testing.assert_array_equal(shifted.phase(ts), plain.phase(ts))


class SignalTests(unittest.TestCase):
    def test_added_signals_sum_their_values(self):
        a = Signal((Component(freq=1, func=np.sin, amp=2, offset=1),))
        b = Signal((Component(freq=3, func=np.cos, offset=-4),))
        ts = np.linspace(0, 1, 50)
        np.testing.assert_allclose(
            (a + b).evaluate(ts), a.evaluate(ts) + b.evaluate(ts)
        )

    def test_empty_signal_is_silent(self):
        np.testing.assert_array_equal(Signal().evaluate(np.arange(3)), [0, 0, 0])

    def test_make_wave_samples_from_start(self):
        signal = Signal((Component(freq=1, func=np.sin),))
        wave = signal.make_wave(duration=0.5, start=0.25, sample_rate=8)
        np.testing.assert_allclose(wave.ts, [0.25, 0.375, 0.5, 0.625])
        np.testing.assert_allclose(wave.ys, signal.evaluate(wave.ts))
