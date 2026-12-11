from collections.abc import Callable
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Component:
    """
    One periodic term in a signal.

    value(t) = offset + amp * func(phase)

    Args:
       freq (float): Frequency in hertz (cycles per second). It's used in phase.
       func (Callable): Periodic wave shape with period 2*pi, such as
            math.sin. Takes an angle in radians.
        amp (float): Peak deviation from the offset, assuming func
            stays within [-1, 1].
        offset (float): Constant added to the output; moves the wave
            up (positive) or down (negative).
    """

    freq: float
    func: Callable[[np.ndarray], np.ndarray]
    amp: float = 1.0
    offset: float = 0.0

    def phase(self, ts: np.ndarray) -> np.ndarray:
        """
        Calculate the phase of the wave at each time.

        phase(t) = 2 * pi * freq * t

        Args:
            ts (np.ndarray): Times in seconds.

        Returns:
            np.ndarray: Phase angle in radians for each time, same shape
                as ts. Not wrapped to [0, 2*pi).
        """
        return 2 * np.pi * self.freq * ts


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

        Each component's phase is the position on its shape, and func gives
        the height there. The height is scaled by amp and shifted by offset,
        and the components are summed.

        Args:
            ts (np.ndarray): Times in seconds.

        Returns:
            np.ndarray: One value per time.

        Example:

            >>> ts = np.array([0, 0.25, 0.5, 0.75])
            >>> wave = Component(freq=1, func=np.sin, amp=3, offset=10)
            >>> Signal((wave,)).evaluate(ts).round(6).tolist()
            [10.0, 13.0, 10.0, 7.0]
        """
        ys = np.zeros_like(ts, dtype=float)
        for c in self.components:
            ys += c.offset + c.amp * c.func(c.phase(ts))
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
