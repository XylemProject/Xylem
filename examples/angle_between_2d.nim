# xylem:job xylem:math.angle_between_2d
# xylem:function angle_between_2d_nim

import std/math

proc angle_between_2d_nim*(x1, y1, x2, y2: float): float =
  arctan2(abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2)
