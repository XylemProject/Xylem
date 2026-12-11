# Routing Philosophy

How Xylem decides which language backend runs a function, and why there are no fixed rules about it.

## The principle

> **Routing is decided per function by measurement, and the measurements are re-run on a schedule. There are no fixed rules like "language X is best for category Y."**

When a job has more than one verified backend (Python, C, Rust, Zig, and so on), the router picks the one that was **measured** to be fastest for that function, on inputs of that shape, on that machine. It doesn't reason from the language's reputation or from the function's category, and nobody maintains a hand-written routing rule. A measurement is the only thing that can make a backend win, and an old measurement is treated as a guess.

## Why there are no fixed rules

Rules based on categories are too coarse to be true, and once they're written down they stop getting checked.

- **The category doesn't predict the winner.** "Physics" or "math" covers very different kernels. One physics kernel may run fastest in Julia and the next in C++, because one depends on loop vectorization and the other on branchy integer code, call overhead, or memory layout. The category describes what the function is about; the winner depends on what the code actually does.
- **The input shape changes the answer.** A backend that wins on 10 elements, where call and marshalling overhead dominate, can lose on 10 million, where throughput dominates, and the reverse.
- **The machine changes the answer.** CPU microarchitecture, compiler and runtime versions, OS and core count all move the results. A rule written on one laptop is a claim about that laptop.
- **Rules go stale silently.** A compiler upgrade or a new backend can flip a result. A hand-written rule never notices; a scheduled re-measurement does.

## What the router actually is

The router is a lookup table of measured winners, not a policy engine.

| Key part | What it is |
|---|---|
| `function_hash` | The content-addressed identity of the job (see below) |
| `input_shape` | A coarse description of the call: size class, element type, and so on |
| `environment_fingerprint` | The CPU model and features, OS, and the toolchain and runtime version of each backend |

For each key the table stores the winning backend, the runner-up measurements, and a **timestamp**. A lookup returns the winner if the entry is fresh enough. If it's missing or stale, the router falls back to the verified reference backend and queues a measurement.

**Status:** today's local catalog orders a job's backends by verification status and then by locally measured timing, and `xylem bench <job>` measures them on the current machine. The fully keyed table, with shape, environment fingerprint and freshness, is the design target this document describes. In both, the router never invents a ranking: it uses only what it has measured.

## Operating rules

1. **Re-measure on a schedule.** Every table entry has an age, and old entries are re-measured routinely, not only when something looks wrong.
2. **A new language means a full matrix test.** When a backend language is added, it's measured against every job it implements, not just the jobs it's "supposed" to be good at.
3. **A new function means measuring every candidate.** A newly cataloged job is measured on every verified backend before any routing decision exists for it.
4. **A change in environment means re-measuring the affected entries.** A new CPU, OS, compiler or runtime version invalidates the entries whose fingerprint it changes, and those are re-measured.
5. **Ties are real results.** If two backends are within measurement noise, record that as a tie. Don't promote a winner on noise.

## Why the measurements can be trusted

Routing by measurement only works if everyone is measuring the same thing. Two features of the catalog make sure of that:

- **Content-addressed identity.** A job is named by the hash of its normalized function. Every backend registered under that job claims to compute the same thing, so a measurement is always tied to one specific function and not to a name that could drift.
- **Verification against the cases.** A backend enters the catalog only if it passes the same cases file as the reference. Fast but wrong is never a candidate, so the router only ever chooses between backends whose answers agree.

Timings are local and never part of the hash. A measurement describes one machine and is never a universal ranking.

## Anti-patterns to avoid

- **Hand-maintained category rules.** Avoid code or config like "route all `math.*` to C" or "numeric kernels go to Julia." Even if it's right today, it will be wrong later and nothing will tell you.
- **Confirmation bias toward the "obvious" winner.** Measure the backend everyone expects to lose as well. Skipping candidates that "won't win" is how surprising winners stay hidden.
- **Routing on stale measurements.** An entry that predates the current compiler, runtime or CPU is a hypothesis, not a fact. Re-measure it before relying on it.
- **Treating one machine's results as universal.** Never ship one machine's winners as defaults for everyone else.
- **Patching in static overrides.** If the router's choice looks wrong, the fix is a better measurement (a better shape key, more representative inputs, a fresh run), not a hard-coded exception.

## Extending it with community measurements (optional)

The measurement table is a natural thing for a community to grow. Because jobs are content-addressed and backends are case-verified, a measurement from one contributor's machine is well defined. It's keyed by the function hash, input shape and environment fingerprint, so it can be shared without ambiguity.

Over time, a shared database could give a new machine a sensible starting guess from similar fingerprints, which local measurement then confirms or overturns. The same rules still apply: entries carry timestamps, measurements from different environments are never mixed, and local measurement always outranks a shared guess. The contribution workflow (submission format, how entries are checked, how to deal with outliers) hasn't been designed yet.
