# xylem:job xylem:math.max2
# xylem:function max2_nim

import std/math

proc max2_nim*(x, y: float): float =
  (if x >= y: x else: y)
