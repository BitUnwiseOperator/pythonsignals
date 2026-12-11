from typing import Any

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes

from signals import Component, Signal, Wave


def plot_wave(wave: Wave, ax: Axes, scale_factor: float = 1, **kwargs: Any) -> None:
    """Plot the real part of a wave on ax, with times multiplied by scale_factor."""
    ax.plot(wave.ts * scale_factor, np.real(wave.ys), **kwargs)


cos_component = Component(freq=440, amp=1.0, func=np.cos)
sin_component = Component(freq=880, amp=1.0, func=np.sin)

signals = {
    "mix": Signal((cos_component, sin_component)),
    "440 Hz cosine": Signal((cos_component,)),
    "880 Hz sine": Signal((sin_component,)),
}

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(len(signals), sharex=True, sharey=True, figsize=(10, 6))

for i, (ax, (name, signal)) in enumerate(zip(axes, signals.items())):
    wave = signal.make_wave(duration=0.01, sample_rate=44100)
    plot_wave(wave, ax, scale_factor=1000, color=f"C{i}", linewidth=2)
    ax.set_title(name, loc="left")
    ax.set_ylabel("amplitude")

axes[-1].set_xlabel("time (ms)")
fig.tight_layout()
plt.show()
