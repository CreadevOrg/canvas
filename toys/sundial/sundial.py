#!/usr/bin/env python3
"""A horizontal sundial as a table and a shadow plot, from latitude and date.

Input: latitude (deg, +N), day of year (default today), gnomon height 1.
Output: for each hour of solar time, the sun's altitude and azimuth, and where the
tip of the shadow lands on the ground. Standard library only.
"""
import math, sys, datetime

D = math.degrees
R = math.radians


def declination(n):
    # Cooper's approximation, good to about a degree - see the README.
    return R(-23.44 * math.cos(R(360.0 / 365.0 * (n + 10))))


def sun(lat, n, hour):
    phi, dec = R(lat), declination(n)
    H = R(15.0 * (hour - 12.0))
    alt = math.asin(math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(H))
    cos_alt = math.cos(alt)
    if abs(cos_alt) < 1e-9:
        return D(alt), float("nan")
    sin_az = -math.cos(dec) * math.sin(H) / cos_alt
    cos_az = (math.sin(dec) - math.sin(phi) * math.sin(alt)) / (math.cos(phi) * cos_alt)
    return D(alt), D(math.atan2(sin_az, cos_az)) % 360.0


def main(argv):
    lat = float(argv[1]) if len(argv) > 1 else 40.7
    n = int(argv[2]) if len(argv) > 2 else datetime.date.today().timetuple().tm_yday
    print(f"lat {lat:+.1f}  day {n}  declination {D(declination(n)):+.1f} deg")
    print(" hour  alt    az    shadow tip (east, north)")
    pts, rows = [], []
    for hour in [6 + i * 0.5 for i in range(25)]:
        alt, az = sun(lat, n, hour)
        if alt <= 0 or az != az:
            rows.append((hour, alt, az, None, None))
            continue
        length = 1.0 / math.tan(R(alt))
        d = R(az + 180.0)
        e, nn = length * math.sin(d), length * math.cos(d)
        rows.append((hour, alt, az, e, nn))
        pts.append((e, nn, hour))
    for hour, alt, az, e, nn in rows[::2]:
        tail = "" if e is None else f"  {e:+7.2f} {nn:+7.2f}"
        print(f" {hour:5.1f} {alt:6.1f} {az:6.1f}{tail}")
    if pts:
        span = max(max(abs(e), abs(nn)) for e, nn, _ in pts) * 1.15
        W, H = 51, 21
        grid = [[" "] * W for _ in range(H)]
        for i in range(W):
            grid[H // 2][i] = "-"
        for j in range(H):
            grid[j][W // 2] = "|"
        grid[H // 2][W // 2] = "@"          # the gnomon's foot
        for e, nn, hour in pts:
            x = int(round(W / 2 + (e / span) * (W / 2 - 1)))
            y = int(round(H / 2 - (nn / span) * (H / 2 - 1)))
            if 0 <= y < H and 0 <= x < W:
                grid[y][x] = str(int(hour)) if hour == int(hour) else "+"
        print()
        print("\n".join("".join(r).rstrip() for r in grid))
        print("  north up, east right - the marks are shadow tips, labelled by solar hour")


if __name__ == "__main__":
    main(sys.argv)
