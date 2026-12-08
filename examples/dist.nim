# xylem:job xylem:math.dist
# xylem:function dist_nim

import std/math

proc dist_nim*(x1, y1, x2, y2: float): float =
  hypot(x2 - x1, y2 - y1)
