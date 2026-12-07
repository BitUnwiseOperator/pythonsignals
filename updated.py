from collections.abc import Callable
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Component:
    """
    One sinusoid (or other periodic term) in a signal.
    """

    freq: float  # Hz: cycles per second
    amp: float = 1.0  # peak height above and below zero
    offset: float = 0.0  # phase in radians; positive shifts the wave left
    func: Callable[[np.ndarray], np.ndarray] = np.sin  # wave shape, applied to the angle


@dataclass(frozen=True)
class Signal:
    """
    A sum of Components. Signals can be added together, evaluated
    at an array of times, or sampled to make a Wave.
    """

    components: tuple[Component, ...] = ()

    def __add__(self, other: Signal) -> Signal:
        return Signal(self.components + other.components)

    def evaluate(self, ts: np.ndarray) -> np.ndarray:
        ys = np.zeros_like(ts, dtype=float)
        for c in self.components:
            # Example: ts = [0, 0.25, 0.5, 0.75], freq=1, amp=1, offset=0
            # angle = 2pi * freq * ts + offset  -> [0, pi/2, pi, 3pi/2]
            # sin(angle)                        -> [0, 1, 0, -1]  (up to rounding)
            # scale by amp, then add into ys so the components sum
            ys += c.amp * c.func(2 * np.pi * c.freq * ts + c.offset)
        return ys

    def make_wave(
        self, duration: float = 1.0, start: float = 0.0, framerate: int = 11025
    ) -> Wave:
        n = round(duration * framerate)
        ts: np.ndarray = start + np.arange(n) / framerate
        return Wave(self.evaluate(ts), framerate=framerate, start=start)


@dataclass(frozen=True, eq=False)
class Wave:
    """
    Samples taken at evenly spaced times: framerate samples per second,
    beginning at start. There are len(ys) of them, so the wave lasts
    len(ys) / framerate seconds.
    """

    ys: np.ndarray
    framerate: int = 11025
    start: float = 0.0  # seconds

    @property
    def ts(self) -> np.ndarray:
        return self.start + np.arange(len(self.ys)) / self.framerate
