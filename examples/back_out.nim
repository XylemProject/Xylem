# xylem:job xylem:math.back_out
# xylem:function back_out_nim

import std/math

proc back_out_nim*(t: float): float =
  1.0 + pow(t - 1.0, 2.0) * (2.70158 * (t - 1.0) + 1.70158)
