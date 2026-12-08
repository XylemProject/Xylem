# xylem:job xylem:math.cubic_out
# xylem:function cubic_out_nim

import std/math

proc cubic_out_nim*(t: float): float =
  1.0 - pow(1.0 - t, 3.0)
