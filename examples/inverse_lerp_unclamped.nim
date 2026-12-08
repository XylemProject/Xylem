# xylem:job xylem:math.inverse_lerp_unclamped
# xylem:function inverse_lerp_unclamped_nim

import std/math

proc inverse_lerp_unclamped_nim*(a, b, x: float): float =
  if a == b:
    return NaN
  return (x - a) / (b - a)
