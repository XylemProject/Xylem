# xylem:job xylem:math.back_in
# xylem:function back_in_nim

import std/math

proc back_in_nim*(t: float): float =
  t * t * (2.70158 * t - 1.70158)
