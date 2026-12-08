# xylem:job xylem:math.quad_out
# xylem:function quad_out_nim

import std/math

proc quad_out_nim*(t: float): float =
  t * (2.0 - t)
