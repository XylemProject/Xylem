# xylem:job xylem:math.ease_out
# xylem:function ease_out_nim

import std/math

proc ease_out_nim*(t: float): float =
  t * (2.0 - t)
