# xylem:job xylem:math.inverse_sqrt
# xylem:function inverse_sqrt_nim

import std/math

proc inverse_sqrt_nim*(x: float): float =
  1.0 / sqrt(x)
