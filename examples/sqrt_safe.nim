# xylem:job xylem:math.sqrt_safe
# xylem:function sqrt_safe_nim

import std/math

proc sqrt_safe_nim*(x: float): float =
  if x < 0.0:
    return NaN
  return sqrt(x)
