"""Per-language statement emitters: one chain step -> the lines that call its port and bind its result.

Every generator (P1 pure files, native segments, hosts) builds its bodies from these, so a step reads the same in
every setup. Binding rules (tuple ports return what the port returns; nothing is wrapped or converted):

  c        `__auto_type r = f(..); const double v_s1_0 = r.x;`      (GCC; struct fields parsed from the port)
  cpp      `const auto [v_s1_0, v_s1_1] = f(..);`                  (structured bindings, any aggregate)
  rust     `let r = f(..); let v_s1_0: f64 = r.x;`                 (#[repr(C)] struct, fields parsed)
  zig      `const r = f(..); const v_s1_0: f64 = r.x;`             (extern struct, fields parsed)
  java     `final var r = C.f(..); final double v_s1_0 = r.x();`  (records, components parsed)
  nim      `let (v_s1_0, v_s1_1) = f(..)`        go `v_s1_0, _ := f(..)`      kotlin `val (v_s1_0, _) = f(..)`
  dart     `final (v_s1_0, _) = f(..);`          python/ruby/julia `a, b = f(..)`   lua `local a, b = f(..)`
  perl     `my ($a, $b) = f(..);`                php `[$a, $b] = f(..);`      js/ts `const [a, b] = f(..);`

Only elements that are read later (`used`) get a binding in languages that reject unused locals (Go, Zig) or where
a binding costs a load (C, Rust, Zig, Java); the destructuring languages name every element or `_`.
"""
from __future__ import annotations

from .common import Arg, StepPlan


def arg_text(backend: str, a: Arg) -> str:
    if a.kind == "lit":
        return a.text
    return "$" + a.text if backend in ("perl", "php") else a.text


def call_text(backend: str, callee: str, step: StepPlan) -> str:
    return f"{callee}({', '.join(arg_text(backend, a) for a in step.args)})"


def bind(backend: str, step: StepPlan, callee: str, used: set, fields: list | None = None, post: str = "") -> list:
    """Lines (no indentation, no trailing newline) that evaluate `step` and bind its elements. `post` is appended to
    the call (Dart: `!` on a port declared `double?`, the type rule's null check)."""
    call = call_text(backend, callee, step) + post
    sid = step.sid
    if step.nret == 1:
        v = f"v_{sid}"
        return {
            "c": [f"const double {v} = {call};"],
            "cpp": [f"const double {v} = {call};"],
            "rust": [f"let {v}: f64 = {call};"],
            "zig": [f"const {v}: f64 = {call};"],
            "nim": [f"let {v} = {call}"],
            "go": [f"{v} := {call}"],
            "java": [f"final double {v} = {call};"],
            "kotlin": [f"val {v} = {call}"],
            "dart": [f"final double {v} = {call};"],
            "python": [f"{v} = {call}"],
            "lua": [f"local {v} = {call}"],
            "ruby": [f"{v} = {call}"],
            "perl": [f"my ${v} = {call};"],
            "php": [f"${v} = {call};"],
            "javascript": [f"const {v} = {call};"],
            "typescript": [f"const {v} = {call};"],
            "julia": [f"{v} = {call}"],
        }[backend]
    names = [f"v_{sid}_{i}" for i in range(step.nret)]
    live = [f"{sid}[{i}]" in used for i in range(step.nret)]
    r = f"r_{sid}"
    if backend in ("c", "rust", "zig", "java"):
        if not fields or len(fields) != step.nret:
            raise ValueError(f"{backend}: can't read the {step.nret} fields of {callee}'s result ({fields})")
        head = {"c": f"__auto_type {r} = {call};", "rust": f"let {r} = {call};", "zig": f"const {r} = {call};",
                "java": f"final var {r} = {call};"}[backend]
        decl = {"c": "const double {n} = {r}.{f};", "rust": "let {n}: f64 = {r}.{f};",
                "zig": "const {n}: f64 = {r}.{f};", "java": "final double {n} = {r}.{f};"}[backend]
        return [head] + [decl.format(n=n, r=r, f=f) for n, f, u in zip(names, fields, live) if u]
    keep = [n if u else "_" for n, u in zip(names, live)]
    return {
        "cpp": [f"const auto [{', '.join(names)}] = {call};"],
        "nim": [f"let ({', '.join(names)}) = {call}"],
        "go": [f"{', '.join(keep)} := {call}"],
        "kotlin": [f"val ({', '.join(keep)}) = {call}"],
        "dart": [f"final ({', '.join(keep)}) = {call};"],
        "python": [f"{', '.join(names)} = {call}"],
        "lua": [f"local {', '.join(names)} = {call}"],
        "ruby": [f"{', '.join(names)} = {call}"],
        "perl": [f"my ({', '.join('$' + n for n in names)}) = {call};"],
        "php": [f"[{', '.join('$' + n for n in names)}] = {call};"],
        "javascript": [f"const [{', '.join(names)}] = {call};"],
        "typescript": [f"const [{', '.join(names)}] = {call};"],
        "julia": [f"{', '.join(names)} = {call}"],
    }[backend]
