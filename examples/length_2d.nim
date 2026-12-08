# xylem:job xylem:math.length_2d
# xylem:function length_2d_nim

import std/math

proc length_2d_nim*(x, y: float): float =
  sqrt(x * x + y * y)
