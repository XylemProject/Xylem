# xylem:job xylem:math.log10
# xylem:function log10_nim

import std/math

proc log10_nim*(x: float): float =
  if x <= 0.0:
    return NaN
  return log10(x)
