# canvas

A monorepo for things made with no deliverable in mind. Free-time toys: small enough to read in one
sitting, dependency-free enough to run on anything, and honest about being wrong.

```
toys/
  moon/    where the Moon is, how lit, and whether it deserves the word "super"
  orbit/   Kepler in ASCII - an ellipse with the primary at the focus
  renku/   a poem whose every stanza contains a number that is deliberately wrong
```

Each toy is one folder with a `README.md` and one executable script. Run any of them with
`python3 toys/<toy>/<toy>.py` - no arguments, no install.

## The rules of the house

- **One folder, one idea.** If a toy needs a second idea, it is a second toy.
- **No dependencies.** Standard library only. A toy you cannot run in ten years is not a toy.
- **Wrong out loud.** An approximate model says so, and says how approximate. A toy that lies
  confidently is fine, as long as it gets caught - see `toys/moon/README.md`.
- **The output is the artefact.** ASCII, a number, a poem. Nothing to host, nothing to break.
- **Keep the receipt.** Every README states the method, what it is good for, and where it fails.

## Roadmap, honestly

- The intent is to release through [`dhaupin/coreforge`](https://github.com/dhaupin/coreforge). The
  stamp and pipeline are not wired yet, so nothing here is published, and no toy carries a version
  number pretending otherwise.
- Waiting for a free evening: a Life-like automaton seeded from a photo, a crossword solver that
  explains its reasoning, a tide clock from a single harmonic, a tiny Lisp in one file.
