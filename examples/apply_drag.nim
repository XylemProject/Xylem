# xylem:job xylem:physics.apply_drag
# xylem:function apply_drag_nim

import std/math

proc apply_drag_nim*(velocity, drag, dt: float): float =
  velocity * (1.0 - drag * dt)
