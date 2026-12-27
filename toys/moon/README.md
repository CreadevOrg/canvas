# moon

Where the Moon is, how lit, and whether the word "super" survives contact with arithmetic.

```sh
python3 toys/moon/moon.py                # now
python3 toys/moon/moon.py 2026-12-24     # any date, UTC
```

Method: a truncated Meeus series for distance (five terms), illumination from the synodic phase, and
an ASCII disc whose terminator is an ellipse of half-width |1 - 2 x illumination|.

Where it lies: the distance is low-precision and the phase is a mean cycle, so expect hours of phase
error and a few hundred km. It is good enough to tell perigee from apogee - the only thing the
supermoon question actually needs.

A supermoon is a syzygy (full or new) landing near perigee (~356,500 km, against ~406,700 at apogee).
The perigee cycle is 27.55 days against the 29.53-day synodic month, so the two drift in and out of
step over about fourteen months. Full and far is the micromoon, and the headline rarely says so.
