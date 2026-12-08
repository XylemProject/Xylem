# xylem:job xylem:math.length_3d
# xylem:function length_3d_nim

import std/math

proc length_3d_nim*(x, y, z: float): float =
  sqrt(x * x + y * y + z * z)
