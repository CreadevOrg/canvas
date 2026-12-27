#!/usr/bin/env python3
"""A renku whose every stanza contains a number that is deliberately wrong.

The poem has to read as if the number is true. The coda lists what is actually so.
"""
import random, sys

# (phrase, the true value as text, unit, the true value as a number)
FACTS = [
    ("the Moon drifts away from Earth", "3.8 cm a year", "cm a year", 3.8),
    ("light takes this long to arrive from the Sun", "8 min 20 s", "seconds", 500),
    ("Saturn's rings are, on average, this thick", "about 10 m", "metres", 10),
    ("a day on Venus outlasts its year by", "roughly 18 days", "days", 18),
    ("stars you can see with the naked eye", "about 9000", "stars", 9000),
    ("the Moon's distance swings between 356500 and", "406700 km", "km", 406700),
]

OPEN = ["somewhere out there", "in the cold arithmetic", "past the last streetlight",
        "between one breath and the next", "where the dark is not a metaphor"]
MID = ["a number is doing quiet work", "the sum is being kept", "a figure holds its breath",
       "something is being counted twice"]
TURN = ["and I believe it", "and nobody checks", "and it is beautiful that way",
        "and the night agrees"]


def main(argv):
    random.seed(int(argv[1]) if len(argv) > 1 else None)
    print()
    for i in range(3):
        fact, true, unit, value = random.choice(FACTS)
        wrong = int(value * random.choice([0.37, 0.5, 2.4, 3.1, 7.0]))
        print(f"  {random.choice(OPEN)},")
        print(f"  {fact} {wrong} {unit} -")
        print(f"  {random.choice(MID)},")
        print(f"  {random.choice(TURN)}.")
        print()
    print("  ---- what is actually so ----")
    for fact, true, unit, value in FACTS:
        print(f"  {fact}: {true}")
    print("\n  (every stanza above lied once, on purpose, and kept the metre.)")


if __name__ == "__main__":
    main(sys.argv)
