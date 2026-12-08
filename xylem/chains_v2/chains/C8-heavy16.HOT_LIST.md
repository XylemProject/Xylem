# C8-heavy16 hot list (locked)

Used by P2, P2u and P4-mix (MIX_PATTERNS.md "Hot set"). Code: `HOT_LIST_OVERRIDES["C8-heavy16"]` and
`HOT_LIST_RULINGS["C8-heavy16"]` in `xylem/chains_v2/runner.py`. The 12 steps the MIX_PATTERNS rule names hot are hot.
The four it doesn't name were ruled by Chasen on 2026-12-08 (task 2026-12-08-1322, fix 5); those per-step readings
are kept in the table below for the record. A later chain-level override (Chasen 2026-12-08 14:10 CT) marks all 16
steps hot; see `C8_HOT_LIST_FLAGS.md`.

| step | job | class | basis |
|---|---|---|---|
| s1 | math.sin_deg | hot | `*_deg` |
| s2 | math.acos_deg | hot | `*_deg` |
| s3 | math.cos_deg | hot | `*_deg` |
| s4 | math.asin_deg | hot | `*_deg` |
| s5 | math.radians | **hot** (chain-level override; strict rule: glue) | ruling: one-flop deg × π/180 conversion, not libm |
| s6 | math.sinc | hot | `sinc` |
| s7 | math.hypot_safe | hot | `hypot*` |
| s8 | math.smootherstep_safe | hot | `smooth*step*` |
| s9 | math.noise1_safe | hot | `noise*` |
| s10 | math.hypot3 | hot | `hypot*` |
| s11 | math.log1p | hot | `log*` |
| s12 | math.expm1 | hot | `exp*` |
| s13 | math.atan_deg | hot | `*_deg` |
| s14 | math.wrap_degrees_safe | **hot** (chain-level override; strict rule: glue) | ruling: "wrap" is explicitly in the glue list |
| s15 | math.triangle_wave_safe | hot | ruling: multi-flop generation, real computation |
| s16 | math.saturate_safe | **hot** (chain-level override; strict rule: glue) | ruling: clamp = min/max pair = implicit glue |

Result: 16 hot, 0 glue. P2 = Rust s1..s16, which is 1 segment and 2 crossings (P2u: 32). This matches
CHAIN_DEFINITIONS.md, which describes C8's P2 as "one Rust segment, 2 crossings".

> C8 chain-level override (Chasen 2026-12-08 14:10 CT): All 16 steps marked hot because C8 is defined in CHAIN_DEFINITIONS.md as the "all hot → one Rust segment → 2 crossings" test case for P2's best-case segmentation. Strict hot/glue rule (MIX_PATTERNS.md) would mark radians, wrap_degrees_safe, saturate_safe as glue, which would fragment C8 into 3 pieces / 6 crossings and destroy its scientific purpose. Override preserves C8's designed test property. The underlying rule remains unchanged for all other chains.
