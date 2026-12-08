# Port gap log

Ports that exist but can't carry what a benchmark needs, and what the chain runner does about each one.
Newest first. A gap is closed by the task named in its entry, and the entry then says so. Entries are never deleted.

---

## 2026-12-08 · 13 more Rust ports were integer-only (closed), and what is still open

**Recorded and closed by:** task 2026-12-08-1240-xylem-rust-float-fix-remaining-14-ports (same pattern as 1226)

**Closed.** These Rust ports took `i32` where the Python reference takes floats. Each is now `f64` in (and `f64` out,
except the three predicates, which keep `bool`), a line-for-line transcription of the Python reference, with Python's
float `%` / `//` where the reference uses them:
`math.angle_diff_deg`, `math.atan2_deg`, `math.ceil_to`, `math.clamp_angle`, `math.even`, `math.hypot4`,
`math.map_range`, `math.mod`, `math.odd`, `math.remap`, `math.shortest_arc_deg`, `math.wrap_180`,
`physics.aabb_overlap`. Checked against the live Python reference on a float grid and an integer grid
(`xylem/backends/rust/tests/test_float_ports.py`). Ten of them now pass the chain runner's type rule. `even`, `odd`
and `aabb_overlap` return `bool`, which may never cross a chain handoff (spec rule 4), so they still read as unusable
there. That is by design, not a gap. No bundled chain uses any of the 13, so no chain setup changed.

**Not a gap:** `math.approx_equal`. Its params were already `f64`; its `i32` is the optional-bool return code
(-1 / 0 / 1), the same encoding the C++ port uses.

**Still open (Rust `i32`, Python takes floats, no C or C++ float port to fall back on):**
`math.abs_value`, `math.max_value`, `math.min_value`, `math.sign`, `math.square`, `util.clamp`. No bundled chain
uses them. `math.next_power_of_two` / `math.is_power_of_two` are integer-domain in Python too (the latter rejects
floats), so they aren't gaps.

**Status:** the 13 are closed once task 1240 is pushed. The six above stay open until a task takes them.

---

## 2026-12-08 · Rust `math.approach` / `math.wrap_value` are integer-only

**Recorded by:** task 2026-12-08-1230-xylem-chain-bench-revisions-three-commits (Chasen's decision 2026-12-08 12:20-12:25)
**Found by:** task 2026-12-08-1032-xylem-chain-runner-and-fixtures (finding 1)
**Closed by:** task 2026-12-08-1226-xylem-rust-approach-wrap-float-fix (queued separately; does not block phase 1)

**Gap.** `examples/approach.rs` and `examples/wrap_value.rs` were written for `i32`
(`approach_rs(current: i32, target: i32, mut step: i32) -> i32`). Chain values are floats, so on chain inputs these
ports compute something else. The chain runner's type rule (`PortIndex.signature_problem`) treats them as missing.

**Affected chains and steps.**

| chain | steps | effect |
|---|---|---|
| C2-scalar-short | s2 `approach` | no pure-Rust setup |
| C6-deep24 | s2 `approach`, s5 `wrap_value`, s23 `approach` | no pure-Rust setup |

So `CHAIN_DEFINITIONS.md`'s "Rust covers every step of all 8 chains" doesn't hold while this gap is open.

**What the runner does** (`xylem/chains_v2/runner.py`, `rust_float_gap()`):
- **P1 / P1n pure Rust** for C2 and C6: listed as
  `incomplete — Rust float gap in approach/wrap_value`, never built or timed (`integrity` reports `ok: None`,
  `time_setup` raises `IncompleteSetup`). All other C2/C6 setups run normally.
- **P5g / P5a** (both hosts) **and P5-today**: Rust's step-time rows for the affected steps are dropped, so the
  Director takes the next-best language for those steps. Rust stays a candidate for every other step. Each setup's
  notes say `rust excluded at …`.
- **P2 / P2u:** unaffected. Both jobs are glue, so they run in Python.
- **P3** (phase 2): the native fallback rule already sends these steps to C++ (`cpp(n)` in the id).

**Live check.** The runner reads the port signature each time. Once task 1226's `f64` ports are in the tree, the
markers and exclusions disappear without a code change. At recording time the laptop's working tree already had
1226's ports (unpushed), so on that tree the gap reads as closed. The tests in `test_runner.py` simulate the `i32`
signature so the behaviour is checked either way.

**Status:** open until task 1226 is pushed. Then update this entry to "closed" with the commit.

🌙
