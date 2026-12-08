# think-dsp

## Required reading: how a signal gets its value

**Phase** is where you are in a wave's cycle. To get a component's value at time `t`
(in seconds), find the phase, look up the wave shape there, then scale by amplitude:

```
phase = 2π * freq * t + offset
value = amp * func(phase)
```

| Name     | Meaning                                                      |
|----------|--------------------------------------------------------------|
| `freq`   | Cycles per second (Hz). Sets how fast the phase advances.    |
| `offset` | Phase at `t = 0`, in radians. One full cycle is 2π.          |
| `func`   | Wave shape, such as `np.sin` or `np.cos`.                    |
| `amp`    | Peak height above and below zero (for sine and cosine).      |

Example: with `freq=1`, `amp=0.5`, `offset=π/2` and `func=np.sin`, at `t = 0.25`
the phase is π, so the value is `0.5 * sin(π) = 0`.

A `Signal` does this for each of its components and adds the results.

### Sampling

A `Wave` holds the values (`ys`) of a signal at evenly spaced times (`ts`, in seconds).
`ts` is not the length of the wave. The length is `len(ys) / sample_rate` seconds.
