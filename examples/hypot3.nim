# xylem:job xylem:math.hypot3
# xylem:function hypot3_nim

import std/math

proc hypot3_nim*(a, b, c: float): float =
  sqrt(a * a + b * b + c * c)
