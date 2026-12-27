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

**What it says, and what I got wrong.** The exact part is real: near noon the required lateral offset
*is* the equation of time - `xg = -0.113` on a unit dial on day 295 (EoT +16 min), `+0.106` on day 45
(EoT -14.6) - and the vertical coordinate is the declination, `yg` running from about -1.4 at the
winter solstice to +0.34 at the summer one at latitude 40.7.

The error figure in this toy is **not trustworthy yet**. I tried to measure "what a dial without the
lateral coordinate would read" by forcing `xg = 0` and keeping the solved `yg`, which is not a dial
anyone would build: a real analemmatic dial chooses `yg` from the noon shadow and lets the other hours
land where they land. The honest comparison has to re-solve `yg` under the constraint `xg = 0` - one
unknown, best fit over the hour marks - and that is not written yet. Two earlier metrics were worse:
one divided by the hour-mark spacing where the geometry had already failed and printed 1481 minutes,
a number that described nothing.

So the open question is narrower and more interesting than the one I set out to answer: *does a dial
that moves its gnomon only north-south read clock time at all, and over what window?* I believe the
answer is a window, and I believe it is wider than the lateral-offset argument suggests, but I have not
shown it and the code currently does not either.

Where it lies:
- declination and the equation of time are both approximations, a degree and a minute respectively;
- the hour marks assume the standard analemmatic ellipse `x = sin H`, `y = sin(lat) cos H`, with no
  refraction and no finite gnomon thickness;
- "clock time" here is mean *local* time: no time zone, no longitude, no daylight saving;
- the error figure is quoted between 10:00 and 14:00 with the sun above 17 degrees, because outside
  that window the question stops being "how wrong is the dial" and becomes "why is the gnomon in the
  flowerbed".

## The portable core, for anyone who renders a sun

Nothing in the solve knows about Earth. Feed it a unit vector toward a light and it returns where to
stand so your shadow lands on a mark:

```
gnomon = mark + (Sx, Sy) / Sz          # S = unit vector toward the sun, z up
```

The planet-specific part is only how you get `S`: declination and the equation of time here, a sun node
or a directional light there. So this travels - a game with a real sun and a real spherical planet can
lift the two lines above and get an analemmatic dial whose gnomon moves on a curve, with no correction
table anywhere. The only thing that does not travel is the honesty: a game's sun is usually a *mean*
sun, and a dial built on it will quietly be up to sixteen minutes out.
