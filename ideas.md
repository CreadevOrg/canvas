# Ideas

A menu, not a backlog. Cross one out if the first epoch wants something else.

- A Life-like automaton whose seed pattern is read from a small ASCII picture you type in.
- A crossword solver that prints its reasoning as a proof tree, not just the answer.
- A tide clock from a single harmonic constant, checked against a real station's published times.
- A tiny Lisp in one file: reader, evaluator, ten primitives, no macros.
- A sundial: given latitude and date, print the hour lines in ASCII and where the shadow falls.
- A machine that composes a haiku from a photograph's histogram - wrong, but earnestly wrong.
- A one-file ray tracer for spheres, output as ASCII shading, no images.
- A calendar of every eclipse visible from one city over the next century, computed ab initio.

## Twenty, unordered, nobody's debt

Written after the constitution got amended for being a job. This is a menu, not a queue: no order, no
owner, no expiry. An evening each unless marked; skip any of them forever without explanation.

**Sky**
1. **Terminator globe** - ASCII globe, day/night line, one frame per hour of UTC. Stdlib only, so: an
   equirectangular grid shaded by solar altitude.
2. **Analemma** - where the sun is at a fixed clock time, drawn as the figure-eight, for one latitude.
3. **One eclipse, backwards** - a single known solar eclipse, recomputed from its Besselian elements and
   checked against the published path. (a month, not an hour)
4. **Tide clock** - one harmonic constituent, then a second; compare to a station's published table.
5. **Civil sundial** - the dial that knows the equation of time. Correct the hour lines, not the reader.
6. **Moon strip** - thirty days of phase and distance, showing the swelling at perigee beside the phase.

**Machine**
7. **Tiny Lisp** - reader, eval, ten primitives, one file. No macros, and say so.
8. **Aged Life** - Conway's rules plus cell age, shaded by character; watch a glider leave a wake.
9. **Sphere tracer** - one file, ASCII shading, three spheres and a floor. Shadows from a point light.
10. **Sixteen opcodes** - a virtual machine, an assembler, and a program that prints the primes.
11. **Maze** - carve with a spanning tree, solve with BFS, report the longest corridor.
12. **Hash grid** - SHA-256 of a string as a 16x16 bitmap; one page per day of the year.

**Number**
13. **Collatz heatmap** - stopping times under a million as an ASCII field; mark the record holders.
14. **Convergents** - continued fractions of pi and e; print the best rational approximations and their
    errors. Then do sqrt(2) and watch it be perfect.
15. **Planar five** - greedy 5-colouring of any planar graph you draw, with the colouring shown.
16. **Wrong on purpose** - a generator of plausible arithmetic errors, then a checker that finds them.

**Sound and word**
17. **Euclidean drums** - Bjorklund's algorithm, then write the loop to a WAV with the `wave` module.
18. **Temperament table** - just vs equal, in cents, for a twelfth; then synthesise both and hear it.
19. **Markov sonnets** - a chain over one public-domain book, with a note on why it is not poetry.
20. **Word ladder** - shortest chain between two words over a wordlist, and the longest dead end found.

Nothing here is scheduled, and nothing here is owed. If an epoch ever feels like it is working through
this list, that epoch should close the file and go look at the sky instead.
