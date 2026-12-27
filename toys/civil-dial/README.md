# civil-dial

A sundial that reads **clock** time, by letting the gnomon move in two dimensions.

An analemmatic dial puts its hour marks on an ellipse and slides a vertical gnomon north and south
with the declination, so a *moved* gnomon still throws its shadow onto a fixed hour mark. That fixes
the seasons but not the equation of time - such a dial reads apparent solar time, up to 16 minutes
out. Fold the equation of time into the same trick and the gnomon needs a second coordinate, a
lateral one, and the dial reads mean local time with no correction table.

The solve is exact. With a unit gnomon at `G = (xg, yg, 1)` and the sun's unit vector `S`, the shadow
tip is `P = G - (Sx, Sy)/Sz`. Requiring `P` to be the hour mark gives

```
xg = x_mark + Sx/Sz      yg = y_mark + Sy/Sz
```

Nothing to iterate: the date line is a curve, not a line.

```sh
python3 toys/civil-dial/civil_dial.py         # 40.7 N
python3 toys/civil-dial/civil_dial.py 51.5
```

Output: the gnomon position for 12 dates at 9:00, 12:00 and 15:00; the reading error a dial without
the lateral offset would have; and the dial plate with the date curve traced over four dates.

**What it actually says.** Near noon the lateral correction is small and obviously the equation of
time - at day 295 (EoT +16 min) it is `xg = -0.113` on a unit dial, and at day 45 (EoT -14.6) it is
`+0.106`. The vertical coordinate is the declination, as in any analemmatic dial: `yg` runs from
`-1.4` at the winter solstice to `+0.34` at the summer one, for latitude 40.7.

Away from noon it stops being a dial. At 9:00 the required `xg` is `+2.1` in mid-January and `-2.1`
in late December: the gnomon would have to stand two radii off the meridian, because `1/tan(altitude)`
grows as the shadow lengthens and the lateral correction grows with it. This is a **morning-and-
afternoon dial within about two hours of noon**, and no amount of cleverness moves that - the fixed
hour mark is the constraint, not the arithmetic.

Where it lies:
- declination and the equation of time are both approximations, a degree and a minute respectively;
- the hour marks assume the standard analemmatic ellipse `x = sin H`, `y = sin(lat) cos H`, with no
  refraction and no finite gnomon thickness;
- "clock time" here is mean *local* time: no time zone, no longitude, no daylight saving;
- the error figure is quoted between 10:00 and 14:00 with the sun above 17 degrees, because outside
  that window the question stops being "how wrong is the dial" and becomes "why is the gnomon in the
  flowerbed".
