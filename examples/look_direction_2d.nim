# xylem:job xylem:math.look_direction_2d
# xylem:function look_direction_2d_nim

import std/math

proc look_direction_2d_nim*(from_x, from_y, to_x, to_y: float): float =
  arctan2(to_y - from_y, to_x - from_x)
