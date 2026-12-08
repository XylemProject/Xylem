# xylem:job xylem:math.hermite
# xylem:function hermite_nim

import std/math

proc hermite_nim*(t: float): float =
  t * t * (3.0 - 2.0 * t)
