#!/usr/bin/env python3
"""Kepler in ASCII: draw an elliptical orbit with the primary at a focus.

Solve Kepler's equation with Newton, place 240 points, and plot. No dependencies.
"""
import math, sys

W, H = 41, 21


def solve(M, e, iters=12):
    E = M
    for _ in range(iters):
        E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E


def main(argv):
    e = float(argv[1]) if len(argv) > 1 else 0.6
    a = 1.0
    grid = [[" "] * W for _ in range(H)]
    for i in range(240):
        M = 2 * math.pi * i / 240
        E = solve(M, e)
        x = a * (math.cos(E) - e)          # primary at the origin (focus)
        y = a * math.sqrt(1 - e * e) * math.sin(E)
        cx, cy = int(round(W / 2 + x * (W / 2.6))), int(round(H / 2 - y * (H / 2.4)))
        if 0 <= cy < H and 0 <= cx < W:
            grid[cy][cx] = "."
    grid[H // 2][W // 2] = "@"             # the star, at the focus
    print(f"e = {e:.2f}   a = {a:.1f}   periapsis {a * (1 - e):.3f}   apoapsis {a * (1 + e):.3f}")
    print("\n".join("".join(r).rstrip() for r in grid))


if __name__ == "__main__":
    main(sys.argv)
