# xylem:job xylem:math.smootherstep01
# xylem:function smootherstep01_nim

import std/math

proc smootherstep01_nim*(t: float): float =
  t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
