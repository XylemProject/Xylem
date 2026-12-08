# xylem:job xylem:math.normalize_3d
# xylem:function normalize_3d_nim

import std/math

proc normalize_3d_nim*(x, y, z: float): (float, float, float) =
  let length = sqrt(x * x + y * y + z * z)
  if length == 0.0:
    return (0.0, 0.0, 0.0)
  (x / length, y / length, z / length)
