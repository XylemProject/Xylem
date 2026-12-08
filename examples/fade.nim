# xylem:job xylem:math.fade
# xylem:function fade_nim

import std/math

proc fade_nim*(t: float): float =
  t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
