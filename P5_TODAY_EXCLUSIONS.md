# P5-today candidate exclusions

Task 2026-12-08-1230 §3c (Chasen 2026-12-08 12:20-12:25). Every chain keeps its P5-today setup. A backend that
can't run a step of a chain through Xylem's existing dispatch (`backend.load` + `backend.call`, pipes for the
H3 backends) on this machine is removed from P5-today's candidate set for that chain only.

Probe: `python -m xylem.chains_v2.runner today-probe` (untimed). For each backend with a usable port for a
step, the step is loaded through the registry and called on every case with the Python-truth arguments; the
value must match within the chain tolerance. The first failure excludes that backend for that chain.
A backend with no port for a step is simply not a candidate for that step (not listed as an exclusion).

Candidate universe (17): python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php. C#, F#, Elixir dispatch through the
registry but have no bench2 harness, so they can't have a step time and can't be P5g's choice.

P5-today setup: pinned serial dispatch, not real-world parallel (host + every child process on one CPU).

Machine: LAPTOP-S6E7UO1K (Windows 11), probed 2026-12-08 13:03 local time.

| chain | excluded backends | candidates left |
|---|---|---|
| C1-vec-steer | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |
| C2-scalar-short | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |
| C3-collision | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |
| C4-color | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |
| C5-physics-step | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |
| C6-deep24 | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |
| C7-cheap16 | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |
| C8-heavy16 | none | 17: python, c, rust, cpp, zig, nim, go, java, kotlin, javascript, typescript, julia, dart, lua, ruby, perl, php |

**Result on this machine: no exclusions.** Coverage of the probe: 1568 (backend, step) pairs with a usable port,
each called on all 4 cases = 6272 registry calls, all within tolerance (C1 83 pairs, C2 85, C3 236, C4 99, C5 115,
C6 406, C7 272, C8 272). The working tree had task 1226's f64 Rust approach/wrap_value (unpushed), so Rust was probed
on C2/C6 too. Without 1226, those Rust steps aren't candidates anyway (PORT_GAP_LOG.md). Re-run the probe on any
other machine before its P5-today rows: exclusions are per machine.

Not an exclusion, but it matters for P5-today timing: Xylem's harness pool keeps at most `XYLEM_MAX_HARNESSES`
(default 3) pipe harnesses alive, one per loaded function. If P5g's choice puts more than 3 pipe steps in a chain,
today's dispatch evicts and restarts harness processes inside the timed loop. Flagged for Chasen (see handoff NEXT.md).

## Reasons

### C1-vec-steer
No exclusions.

### C2-scalar-short
No exclusions.

### C3-collision
No exclusions.

### C4-color
No exclusions.

### C5-physics-step
No exclusions.

### C6-deep24
No exclusions.

### C7-cheap16
No exclusions.

### C8-heavy16
No exclusions.

