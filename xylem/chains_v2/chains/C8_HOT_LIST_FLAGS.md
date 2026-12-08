# C8 hot list flags

C8 chain-level override (Chasen 2026-12-08 14:10 CT): All 16 steps marked hot because C8 is defined in CHAIN_DEFINITIONS.md as the "all hot → one Rust segment → 2 crossings" test case for P2's best-case segmentation. Strict hot/glue rule (MIX_PATTERNS.md) would mark radians, wrap_degrees_safe, saturate_safe as glue, which would fragment C8 into 3 pieces / 6 crossings and destroy its scientific purpose. Override preserves C8's designed test property. The underlying rule remains unchanged for all other chains.
