"""Benchmark v2 (`bench2`): the timing driver the chain benchmark builds on.

Design: handoffs/morning-queue-2026-12-08/I-benchmark-v2-design/BENCHMARK_V2_HARNESS_DESIGN.md (+ SNIPPETS.md),
extended by handoffs/2026-12-08-0911-xylem-chain-benchmark-design-finalization (locked).

    driver.py       policy: warm-up, iteration scaling, 10 runs, median + IQR, gates, floors, canaries, CSV + Markdown
    langs.py        per-backend build + launch of xylem/backends/<lang>/bench2_harness.<ext>
    native_host.py  pipe host for the C / C++ / Rust / Zig harness DLLs (the timing loop runs inside the DLL)
"""
