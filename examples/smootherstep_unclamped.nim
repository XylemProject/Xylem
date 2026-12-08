# xylem:job xylem:math.smootherstep_unclamped
# xylem:function smootherstep_unclamped_nim

import std/math

proc smootherstep_unclamped_nim*(edge0, edge1, x: float): float =
  if edge0 == edge1:
    return NaN
  let t = (x - edge0) / (edge1 - edge0)
  return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)
