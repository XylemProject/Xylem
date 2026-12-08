# xylem:job xylem:math.angle_between_3d
# xylem:function angle_between_3d_nim

import std/math

proc angle_between_3d_nim*(x1, y1, z1, x2, y2, z2: float): float =
  let cx = y1 * z2 - z1 * y2
  let cy = z1 * x2 - x1 * z2
  let cz = x1 * y2 - y1 * x2
  arctan2(sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2)
