# xylem:job xylem:math.manhattan
# xylem:function manhattan_nim

import std/math

proc manhattan_nim*(x1, y1, x2, y2: float): float =
  abs(x2 - x1) + abs(y2 - y1)
