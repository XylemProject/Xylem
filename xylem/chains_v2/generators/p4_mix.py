"""P4-mix: TypeScript host on Deno, `physics.*` steps in Go (c-shared, cgo), hot `math.*` / `render.*` steps in Rust
(else C++), glue in TS. Two native libraries, two runtimes (Go's scheduler inside a V8 host). Phase 3.

The host and ABI handling are P3's (p3_deno_host.generate); this module only fixes the language assignment rule.
"Mobile" is not claimed: the id says P4-mix (MIX_PATTERNS.md "Naming honesty").
"""
from __future__ import annotations

from . import p3_deno_host
from .common import Artifact, ChainPlan


def generate(plan: ChainPlan, step_langs: list, setup_id: str, abi: str, trace: bool = False) -> Artifact:
    a = p3_deno_host.generate(plan, step_langs, setup_id, abi, trace)
    a.notes.insert(0, "P4-mix: Go segments via cgo c-shared (Go runtime starts inside the Deno process)")
    return a
