# xylem:job xylem:math.smoothstep_unclamped
# xylem:function smoothstep_unclamped_nim

import std/math

proc smoothstep_unclamped_nim*(edge0, edge1, x: float): float =
  if edge0 == edge1:
    return NaN
  let t = (x - edge0) / (edge1 - edge0)
  return t * t * (3.0 - 2.0 * t)
