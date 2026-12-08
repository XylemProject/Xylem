# xylem:job xylem:math.exp10
# xylem:function exp10_nim

import std/math

proc exp10_nim*(x: float): float =
  pow(10.0, x)
