# xylem:job xylem:math.log
# xylem:function log_nim

import std/math

proc log_nim*(x: float): float =
  if x <= 0.0:
    return NaN
  return ln(x)
