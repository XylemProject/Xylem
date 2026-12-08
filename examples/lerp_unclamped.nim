# xylem:job xylem:math.lerp_unclamped
# xylem:function lerp_unclamped_nim

import std/math

proc lerp_unclamped_nim*(a, b, t: float): float =
  a + (b - a) * t
