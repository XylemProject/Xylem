# xylem:job xylem:math.hypot4
# xylem:function hypot4_nim

import std/math

proc hypot4_nim*(a, b, c, d: float): float =
  sqrt(a * a + b * b + c * c + d * d)
