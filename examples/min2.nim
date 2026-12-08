# xylem:job xylem:math.min2
# xylem:function min2_nim

import std/math

proc min2_nim*(x, y: float): float =
  (if x <= y: x else: y)
