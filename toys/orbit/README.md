# orbit

Kepler in ASCII. An elliptical orbit with the primary sitting at a focus, where it belongs.

```sh
python3 toys/orbit/orbit.py        # e = 0.60
python3 toys/orbit/orbit.py 0.9    # a comet
```

Method: solve `E - e sin E = M` by Newton, then `x = a(cos E - e)`, `y = a sqrt(1-e^2) sin E`.
Three centuries on, still the whole trick.

Where it lies: 240 samples scattered on a coarse character grid, so the curve has gaps and the scale
is not isotropic. It is a picture of the shape, not a measurement of it.
