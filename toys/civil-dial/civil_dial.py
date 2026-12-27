#!/usr/bin/env python3
"""A dial that reads clock time: the gnomon sits on a two-dimensional date line.

An analemmatic dial puts its hour marks on an ellipse and moves a vertical gnomon along the
meridian as the declination changes - so the shadow of a *moved* gnomon lands on a fixed hour
mark. What such a dial cannot do is the equation of time: it reads apparent solar time, always
up to ~16 minutes out. Fold the equation of time into the same trick and the gnomon needs a
second coordinate - a lateral offset - and the dial reads mean local time with no table at all.

Solve it exactly: with a unit gnomon at G = (xg, yg, 1) and the sun's unit vector S, the
shadow tip is P = G - (1/Sz) * (Sx, Sy). Require P to be the hour mark, and
    xg = x_mark + Sx/Sz,   yg = y_mark + Sy/Sz
so there is nothing to iterate - the date line is a curve, not a line.
"""
import math, sys, datetime

R = math.radians
D = math.degrees


def declination(n):
    return -23.44 * math.cos(R(360.0 / 365.0 * (n + 10)))


def equation_of_time(n):
    """Minutes, apparent minus mean. Approximate, worst case a minute or so."""
    B = R(360.0 * (n - 81) / 364.0)
    return 9.87 * math.sin(2 * B) - 7.53 * math.cos(B) - 1.5 * math.sin(B)


def sun(lat, n, clock_hour):
    phi, dec = R(lat), R(declination(n))
    H = R(15.0 * (clock_hour - 12.0) + equation_of_time(n) / 4.0)
    alt = math.asin(math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(H))
    ca = math.cos(alt)
    if abs(ca) < 1e-9:
        return None
    sin_az = -math.cos(dec) * math.sin(H) / ca
    cos_az = (math.sin(dec) - math.sin(phi) * math.sin(alt)) / (math.cos(phi) * ca)
    az = math.atan2(sin_az, cos_az)
    return (ca * math.sin(az), ca * math.cos(az), math.sin(alt))   # east, north, up


def mark(lat, clock_hour):
    """Analemmatic hour mark on the ellipse, apparent-time convention, R = 1."""
    H = R(15.0 * (clock_hour - 12.0))
    return (math.sin(H), math.sin(R(lat)) * math.cos(H))


def gnomon(lat, n, clock_hour):
    S = sun(lat, n, clock_hour)
    if not S or S[2] <= 0.02:
        return None
    xm, ym = mark(lat, clock_hour)
    return (xm + S[0] / S[2], ym + S[1] / S[2], S)


def main(argv):
    lat = float(argv[1]) if len(argv) > 1 else 40.7
    print(f"latitude {lat:+.1f}  -  gnomon position that makes a unit dial read clock time")
    print(" day   EoT   h=9            h=12           h=15          (xg, yg)")
    for n in (15, 45, 80, 110, 140, 172, 200, 230, 265, 295, 325, 355):
        row = f" {n:3d} {equation_of_time(n):+5.1f}"
        for h in (9, 12, 15):
            g = gnomon(lat, n, h)
            row += f"   ({g[0]:+.3f},{g[1]:+.3f})" if g else "        --        "
        print(row)
    print()
    # how far a classic analemmatic dial (xg = 0) would be out, in minutes of time
    print(" reading error of a dial that ignores the lateral offset (minutes):")
    worst = (0, 0, 0)
    for n in range(1, 366, 5):
        for h in (7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17):
            g = gnomon(lat, n, h)
            if not g or g[2][2] < 0.18:
                continue
            S = g[2]
            px, py = -S[0] / S[2], g[1] - S[1] / S[2]
            mx, my = mark(lat, h)
            mx2, my2 = mark(lat, h + 1)
            step = math.hypot(mx2 - mx, my2 - my)
            minutes = 60.0 * math.hypot(px - mx, py - my) / step
            if minutes > worst[0]:
                worst = (minutes, n, h)
    print(f"   worst inside two hours of noon, sun above 10 deg: {worst[0]:.1f} min"
          f" (day {worst[1]}, {worst[2]}:00)")
    print("   the miss is the equation of time plus the price of a fixed mark: the offset is a")
    print("   few centimetres near noon and grows without bound as the shadow lengthens.")
    print()
    # the dial plate, with the date curve traced over one day at each of four dates
    W, H = 61, 24
    grid = [[" "] * W for _ in range(H)]
    for i in range(W):
        grid[H // 2][i] = "-"
    for j in range(H):
        grid[j][W // 2] = "|"
    ext = 0.0
    for n in (80, 355):
        for h in [6 + 0.25 * i for i in range(49)]:
            g = gnomon(lat, n, h)
            if g:
                ext = max(ext, abs(g[0]), abs(g[1]))
    ext = max(ext, 1.05)
    sx, sy = (W // 2 - 2) / ext, (H // 2 - 1) / ext
    for h in range(6, 19):
        xm, ym = mark(lat, h)
        cx, cy = int(round(W // 2 + xm * sx)), int(round(H // 2 - ym * sy))
        if 0 <= cy < H and 0 <= cx < W:
            grid[cy][cx] = str(h % 10)
    for n, ch in ((80, "e"), (172, "s"), (265, "a"), (355, "w")):
        for h in [6 + 0.1 * i for i in range(121)]:
            g = gnomon(lat, n, h)
            if not g:
                continue
            cx = int(round(W // 2 + g[0] * sx))
            cy = int(round(H // 2 - g[1] * sy))
            if 0 <= cy < H and 0 <= cx < W and grid[cy][cx] in " |" or (
                    0 <= cy < H and 0 <= cx < W and grid[cy][cx] == " "):
                grid[cy][cx] = ch
    grid[H // 2][W // 2] = "@"
    print("\n".join("".join(r).rstrip() for r in grid))
    print("  hour marks 6..18, @ the origin, and the date curve: e=equinox s=solstice")
    print("  a=autumn w=winter. The curve is where the gnomon stands, not where it points.")


if __name__ == "__main__":
    main(sys.argv)
