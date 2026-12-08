# xylem:job xylem:math.damp
# xylem:function damp_nim

import std/math

proc damp_nim*(current, target, rate, dt: float): float =
  current + (target - current) * (1.0 - exp(-rate * dt))
