from updated import Signal, Component
import numpy as np


cos_component = Component(freq=440, amp=1.0, offset=0, func=np.cos)
sin_component = Component(freq=880, amp=0.5, offset=0, func=np.sin)
mixed_signal: Signal = Signal(components=(cos_component, sin_component))

wave = mixed_signal.make_wave(duration=0.5, start=0, framerate=11025)
print(wave)
