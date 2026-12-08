# xylem:job xylem:math.step
# xylem:function step_nim

import std/math

proc step_nim*(edge, x: float): float =
  if x < edge:
    return 0.0
  return 1.0
