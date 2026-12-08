"""Chain-v2 generators: one module per setup pattern (MIX_PATTERNS.md).

  p1_pure          P1 pure same-language (+ P1n fusion control)
  p2_python_host   P2 / P2u: Python host, hot segments native via ctypes (also the P5g/P5a Python-host build)
  p3_deno_host     P3: TypeScript host on Deno, native segments via Deno.dlopen (P3-sbv | P3-outptr)
  p4_mix           P4-mix: TypeScript host, physics segments in Go (c-shared), hot math/render in Rust
  p5_routing       P5g / P5a choice rules (greedy, exact DP) + the C++-host build (pair B, H1)
  p5_today         P5-today: Python host through Xylem's existing backend dispatch (backend.call, H2/H3)

Shared: common (ports, plan, naming), lang_emit (per-language step statements), native_segments (segment DLLs).
"""
