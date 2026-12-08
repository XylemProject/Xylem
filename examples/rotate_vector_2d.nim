# xylem:job xylem:math.rotate_vector_2d
# xylem:function rotate_vector_2d_nim

import std/math

proc rotate_vector_2d_nim*(vx, vy, angle_radians: float): (float, float) =
  let c = cos(angle_radians)
  let s = sin(angle_radians)
  (vx * c - vy * s, vx * s + vy * c)
