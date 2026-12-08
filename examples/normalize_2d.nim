# xylem:job xylem:math.normalize_2d
# xylem:function normalize_2d_nim

import std/math

proc normalize_2d_nim*(x, y: float): (float, float) =
  let length = sqrt(x * x + y * y)
  if length == 0.0:
    return (0.0, 0.0)
  (x / length, y / length)
