# Cmix-mixed20 — rationale and per-step winner evidence

Task 2026-12-10-0834 change 3. Phase 1.5 refuted routing *as tested*: the router could only choose {host, rust}, and
on C6 one language (Zig) was fastest at nearly every step, so per-step routing had nothing to gain. Cmix is a chain
where the phase-1 data says **no single language is fastest at every step**, so a later sweep can ask whether a router
with a wider candidate set matches or beats the best pure language. **Nothing has been timed on Cmix.** The winners
below are predictions from other chains' per-step timings; the first job of any Cmix sweep is to re-measure them.

File: `Cmix-mixed20.chain.json` (20 steps, 6 inputs, 4 cases, Python truth + full trace inside the file). It is not in
`spec.CHAIN_ORDER`, so the locked 8-chain set, `_python_truth.json` and the phase-1 tooling are unchanged.
Test: `xylem/chains_v2/tests/test_cmix.py`.

## How steps were chosen

Source: phase-1 per-step isolated timings (`step_timings.csv`, overnight 2026-12-09, 17 backends, v2 gates), from the
phase-1 handoff `2026-12-08-1015`. A job qualifies only if its winner on the source step is

1. gate-eligible (timed, checksum, linear, canary, **not at the noise floor**, not unstable),
2. the fastest row overall, including rows that failed a gate (this rules out the many "Rust wins" where C/C++/Zig
   were faster but at the floor), and
3. ahead of the eligible runner-up by more than the two IQRs combined.

Of 93 phase-1 steps, 16 pass all three: 12 Zig (libm-heavy and branchy scalar steps: sin_deg, sinc, hypot ×2,
hypot_safe, wrap_degrees_safe, triangle_wave_safe, noise1_safe, rotate/reflect_2d, rgb↔hsv), 2 Julia (acos_deg,
asin_deg), 1 C++ (spring_damper) and 1 Rust (saturate_safe). The other 77 are at the noise floor, within IQR, or won
by an interpreted language only because every compiled row was at the floor. Cmix is built from exactly those jobs, chained
so values stay in each function's domain and finite. F0 (the crossing-cost ladders) is not per-step evidence; it only
prices crossings, and today it covers only python→rust and cpp→rust.

## Per-step expected winners

| step | job | expected winner | evidence (phase 1, ns per call: winner vs runner-up; margin; IQR sum) | key |
|---|---|---|---|---|
| s1 | math.sin_deg | zig | C8 s1: zig 2.388 vs cpp 3.123 (+30.8%; 0.736 > 0.217) | E1 |
| s2 | math.acos_deg | julia | C8 s2: julia 3.215 vs zig 3.607 (+12.2%; 0.392 > 0.165) | E2 |
| s3 | math.wrap_degrees_safe | zig | C8 s14: zig 2.079 vs rust 2.302 (+10.7%; 0.222 > 0.116) | E3 |
| s4 | math.sin_deg | zig | E1 | E1 |
| s5 | math.asin_deg | julia | C8 s4: julia 3.314 vs zig 3.802 (+14.7%; 0.488 > 0.140) | E4 |
| s6 | math.hypot_safe | zig | C8 s7: zig 2.791 vs nim 3.329 (+19.3%; 0.539 > 0.164) | E5 |
| s7 | physics.spring_damper | cpp | C5 s6: cpp 0.837 vs zig 0.982 (+17.4%; 0.146 > 0.069) | E6 |
| s8 | math.triangle_wave_safe | zig | C8 s15: zig 1.696 vs java 3.327 (+96.2%; 1.632 > 0.216) | E7 |
| s9 | math.saturate_safe | rust | C8 s16: rust 0.642 vs cpp 0.695 (+8.2%; 0.053 > 0.040); zig 1.063 (+66%) | E8 |
| s10 | math.sinc | zig | C8 s6: zig 2.634 vs c 3.523 (+33.8%; 0.889 > 0.149) | E9 |
| s11 | math.noise1_safe | zig | C8 s9: zig 2.490 vs rust 2.621 (+5.3%; 0.131 > 0.115) | E10 |
| s12 | math.acos_deg | julia | E2 | E2 |
| s13 | math.wrap_degrees_safe | zig | E3 | E3 |
| s14 | math.sin_deg | zig | E1 | E1 |
| s15 | math.asin_deg | julia | E4 | E4 |
| s16 | math.hypot_safe | zig | E5 | E5 |
| s17 | physics.spring_damper | cpp | E6 | E6 |
| s18 | math.triangle_wave_safe | zig | E7 | E7 |
| s19 | math.saturate_safe | rust | E8 | E8 |
| s20 | math.sinc | zig | E9 | E9 |

Expected winners: zig ×12, julia ×4, cpp ×2, rust ×2. **16 winner shifts** across 20 steps (required: ≥3).

Restricted to what a router can reach (candidates {host, rust, zig, c}): the Julia steps' best reachable language is
Zig (acos 3.607, asin 3.802 vs C 3.73 / C++ 3.75). That leaves zig ×16, cpp ×2 (cpp host only), rust ×2: still
**8 shifts** (z→cpp→z→rs→z, twice).

## Caveats (read before citing any of this)

- **Single-run evidence.** Every row above is one phase-1 measurement at ~1–4 ns per call. Only Zig's per-step lead on
  hypot was replicated (phase 1 and phase 1.5 r1/r1000 on C6); the Julia, C++ and Rust leads were not. Thin margins:
  E10 (noise1_safe, margin 0.131 vs IQR sum 0.115) and E8 (saturate_safe vs C++, 0.053 vs 0.040). E8's lead over Zig
  is large (+66%).
- **Arguments differ.** The evidence comes from C8/C5 argument values; Cmix feeds the same jobs different values. libm
  cost can depend on the argument range.
- **Gains are small next to crossings.** The non-Zig wins are 0.05–0.5 ns per step; a cpp→rust crossing is
  ~0.7–1.5 ns (phase 1.5 F0 run 2). A cost-aware router (P5a) may rationally stay pure Zig. That is a valid answer,
  not a flaw in the chain.
- **Not routable yet.** No host can put a step in Zig today (`native_segments.SEG_LANGS` = rust/cpp/c/go; the C++
  host accepts rust/c), F0 has no host→zig or host→c ladders, and Julia is not a segment language. See the task
  handoff for the change-1 finding.
- **libm tolerance.** Like C8, the chain carries a named 1e-10 absolute tolerance (`tolerance_reason`) because
  sin/acos/asin/hypot differ between C runtimes at ~1e-13.

🌙 Chaki, 2026-12-10
