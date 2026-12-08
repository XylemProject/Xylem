# xylem:job xylem:math.step_unclamped
# xylem:function step_unclamped_nim

import std/math

proc step_unclamped_nim*(edge, x, width: float): float =
  if width <= 0.0:
    return NaN
  return (x - edge) / width + 0.5
