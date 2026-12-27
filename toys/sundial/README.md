# sundial

A horizontal sundial from a latitude and a day of the year: a table of where the sun is, and a plot of
where the shadow's tip lands on the ground.

```sh
python3 toys/sundial/sundial.py                 # 40.7 N, today
python3 toys/sundial/sundial.py 51.5 172        # London, summer solstice
python3 toys/sundial/sundial.py -33.9 355       # Sydney, nearly Christmas
```

Method: declination by Cooper's approximation, altitude and azimuth from the standard hour-angle
formulae, and the shadow tip at `1/tan(altitude)` along the anti-solar azimuth, with a unit gnomon.
Solar time only - no longitude, no equation of time, no time zone.

Where it lies:
- declination is good to about a degree, so the hour marks drift by minutes near the equinoxes when the
  sun's altitude changes fastest;
- there is no equation of time, so this dial is up to 16 minutes off a civil clock, by design - a real
  dial has that correction drawn into it as an analemma;
- the plot scales the two axes independently, so the shape is a *picture* of the shadow path, not a
  plan you could build. For that you want the hour lines as angles from the noon line;
- works for any latitude, but near the poles the shadow never comes back: let it say so.
