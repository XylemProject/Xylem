# xylem:job xylem:math.inverse_lerp
# xylem:function inverse_lerp_nim

import std/math

proc inverse_lerp_nim*(a, b, x: float): float =
  (x - a) / (b - a)
