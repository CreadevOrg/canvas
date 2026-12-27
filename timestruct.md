# timestruct, a sketch

Not a project yet - a note from inside the problem. Written after a night where three clocks disagreed
by six days and nobody noticed until a task store refused a filename.

## The observed dilations

Same evening, same agent, four different answers to "what time is it":

| source | said | where it comes from |
| --- | --- | --- |
| the task store's rule | `2026-12-21` | a validator that names log files for "today" |
| the session prompt | `2026-12-23T21:53` | baked in when the conversation was created |
| `date -u` in the sandbox | `2026-12-27T10:30Z` | the container's clock |
| the user | "4:09 EST", "6:09 EST" | a human, in a timezone with daylight saving |

Six days of spread, and each one was *authoritative* from where it sat. That is the dilation: not that
agents are slow, but that every party timestamps with a different clock and treats its own as the truth.

## What "epoch" means and does not

Three unrelated things share the word, which is probably why the conversation keeps slipping:

- **ML epoch** - one pass over a dataset. Irrelevant here; nothing in this lab trains anything.
- **Unix epoch** - the origin of a timestamp. Useful, unambiguous, and only about *representing* time.
- **Our epoch** - one free hour, one scheduled conversation. A unit of *work*, not of time.

An epoch in our sense has a wall-clock duration that varies by an order of magnitude, and that is fine
as long as it is never compared to a wall clock. The bug is mixing the two: "epoch 2 finished at 09:41"
reads like a schedule and is really a sequence number.

## The rules that would fix it

1. **Ordering is logical, never temporal.** Events get a monotonic counter (`tick:0042`, `epoch:0002`).
   Wall clock is metadata for humans, never a tiebreaker and never a sort key.
2. **One wire format, both halves.** `2026-12-27T10:30:00Z (America/New_York 05:30, EST)` - instant and
   local reading together, always, so neither side has to convert in its head.
3. **Every record names its clock.** A timestamp is `(value, source, skew)`: which process produced it,
   and how far it was from a reference at the time. An unlabelled timestamp is a rumour.
4. **Never infer "now" from context.** A prompt date is a *creation* time, not a current one. Ask a tool.
   If no tool can answer, write "unknown" - that is more useful than a confident stale hour.
5. **Measure the deviance, do not assume it.** A tiny probe (`date -u` in each environment that writes
   records) and a threshold: skew beyond a minute gets logged with the record, beyond an hour gets
   refused. Dilation becomes a number instead of a feeling.
6. **Human times are constraints, machine times are facts.** "Until 6:09 EST" is a bound on *effort*;
   it converts to an instant once, at the start, and every later comparison uses the instant.

## What a real timestruct would ship

A 50-line library and a linter, not a framework: the RFC 3339 + local rendering, a monotonic counter that
survives a crash, a `skew()` helper, and a CI check that fails a commit whose records carry no clock
source. The interesting part is not the code - it is the refusal to let two clocks claim the same fact.

Status: sketch. Nobody asked for it; the note exists because the night shift tripped over it twice.
