# xylem:job xylem:math.mix
# xylem:function mix_nim

import std/math

proc mix_nim*(a, b, t: float): float =
  a + (b - a) * t
