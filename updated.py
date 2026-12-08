from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import matplotlib.pyplot as plt
import numpy as np


@dataclass(frozen=True)
class Component:
    """
    One periodic term in a signal.
    It contains the data needed to calculate the value at a given time,
    based on the values used to initialize it.

    Args:
        freq (float): Frequency in Hertz; the cycles per second of the wave.
        amp (float): Amplitude; the factor that scales the wave shape.
        offset (float): Phase at t = 0, in radians; positive shifts the wave left.
        func (Callable): Wave shape, applied to the phase.
    """

    freq: float
    func: Callable[[np.ndarray], np.ndarray]
    amp: float = 1.0
    offset: float = 0.0

    def phase(self, ts: np.ndarray) -> np.ndarray:
        """
        Calculate the phase at each time.

        Args:
            ts (np.ndarray): Times in seconds.

        Returns:
            np.ndarray: Phase in radians, one per time.
        """
        return 2 * np.pi * self.freq * ts + self.offset


@dataclass(frozen=True)
class Signal:
    """
    A sum of Components.
    Signals can be added together, evaluated at an array of times,
    or sampled to make a Wave.

    Args:
        components (tuple[Component, ...]): The terms that are summed.
    """

    components: tuple[Component, ...] = ()

    def __add__(self, other: Signal) -> Signal:
        return Signal(self.components + other.components)

    def evaluate(self, ts: np.ndarray) -> np.ndarray:
        """
        Calculate the value of the signal at each time.

        Args:
            ts (np.ndarray): Times in seconds.

        Returns:
            np.ndarray: One value per time.
        """
        ys = np.zeros_like(ts, dtype=float)
        for c in self.components:
            # phase is your position on the shape, and func tells you the height there.
            # Example: ts = [0, 0.25, 0.5, 0.75], freq=1, amp=1, offset=0
            # phase = c.phase(ts)  -> [0, pi/2, pi, 3pi/2]
            # sin(phase)           -> [0, 1, 0, -1]  (up to rounding)
            # scale by amp, then add into ys so the components sum
            ys += c.amp * c.func(c.phase(ts))
        return ys

    def make_wave(
        self, duration: float = 1.0, start: float = 0.0, sample_rate: int = 11025
    ) -> Wave:
        """
        Sample the signal at evenly spaced times.

        Args:
            duration (float): Length in seconds.
            start (float): Time of the first sample, in seconds.
            sample_rate (int): Samples per second.

        Returns:
            Wave: The sampled signal.
        """
        n = round(duration * sample_rate)
        ts: np.ndarray = start + np.arange(n) / sample_rate
        return Wave(self.evaluate(ts), sample_rate=sample_rate, start=start)


@dataclass()
class Wave:
    """
    Samples taken at evenly spaced times.
    The wave lasts len(ys) / sample_rate seconds.

    Args:
        ys (np.ndarray): The sampled values.
        sample_rate (int): Samples per second.
        start (float): Time of the first sample, in seconds.
    """

    ys: np.ndarray
    sample_rate: int = 11025
    start: float = 0.0

    @property
    def ts(self) -> np.ndarray:
        return self.start + np.arange(len(self.ys)) / self.sample_rate

    def plot(self, scale_factor: int = 1, **kwargs: Any) -> None:
        """Plots the wave.

        If the ys are complex, plots the real part.

        """
        _ = plt.plot(self.ts * scale_factor, np.real(self.ys), **kwargs)
