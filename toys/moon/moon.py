#!/usr/bin/env python3
"""Where the moon is, how lit, and whether it deserves the word "super".

Low-precision series (Meeus ch. 47 truncated), good to a few hundred km - enough to
tell perigee from apogee, not enough to argue with an ephemeris. No dependencies.
"""
import math, sys, datetime

SYNODIC, ANOMALISTIC = 29.530588853, 27.554549878
NEW_0 = datetime.datetime(2000, 1, 6, 18, 14, tzinfo=datetime.timezone.utc)
PERIGEE_0 = datetime.datetime(2000, 1, 5, 0, 0, tzinfo=datetime.timezone.utc)
PERIGEE, APOGEE = 356_500, 406_700


def days(dt, ref=NEW_0):
    return (dt - ref).total_seconds() / 86400.0


def state(dt):
    dn = days(dt)
    phase = (dn % SYNODIC) / SYNODIC
    illum = (1 - math.cos(2 * math.pi * phase)) / 2
    mp = 2 * math.pi * ((days(dt, PERIGEE_0) % ANOMALISTIC) / ANOMALISTIC)
    d = 2 * math.pi * (((dn + 0.0) % SYNODIC) / SYNODIC) * 1.0  # mean elongation, scaled
    d = 2 * math.pi * (dn % SYNODIC) / SYNODIC
    km = (385_000.56 - 20_905.355 * math.cos(mp) - 3_699.111 * math.cos(2 * d - mp)
          - 2_955.968 * math.cos(2 * d) - 569.925 * math.cos(2 * mp))
    return phase, illum, mp, km


def moon_art(illum, width=19):
    rows = []
    for y in range(-8, 9):
        line = ""
        for x in range(-width, width + 1):
            u, v = x / 2.0, float(y)
            if u * u + v * v > 81:
                line += " "
                continue
            # terminator drawn as an ellipse whose half-width is |1-2*illum|
            k = abs(1 - 2 * illum)
            lit_side = u > 0 if illum <= 0.5 else -u > 0
            inside = (u / max(k, 0.08)) ** 2 + (v / 9.0) ** 2 <= 1.0
            line += "@" if (inside != lit_side and illum < 0.995) else ("@" if illum >= 0.995 else ".")
        rows.append(line.rstrip())
    return "\n".join(rows)


def main(argv):
    dt = (datetime.datetime.fromisoformat(argv[1]).replace(tzinfo=datetime.timezone.utc)
          if len(argv) > 1 else datetime.datetime.now(datetime.timezone.utc))
    phase, illum, mp, km = state(dt)
    names = ["new", "waxing crescent", "first quarter", "waxing gibbous",
             "full", "waning gibbous", "last quarter", "waning crescent"]
    print(f"{dt:%Y-%m-%d %H:%M} UTC")
    print(f"phase {names[int((phase * 8 + 0.5)) % 8]:<16} {illum * 100:5.1f}% lit")
    print(f"distance {km:9.0f} km  ({100 * (km - PERIGEE) / (APOGEE - PERIGEE):5.1f}% of the way to apogee)")
    note = "near perigee" if km < 362_000 else "near apogee" if km > 404_000 else "mid-range"
    if illum > 0.98 and km < 362_000:
        note += " - a supermoon by the usual definition"
    elif illum > 0.98 and km > 404_000:
        note += " - full and far: a micromoon, whatever the headline said"
    print(note)
    print()
    print(moon_art(illum))


if __name__ == "__main__":
    main(sys.argv)
