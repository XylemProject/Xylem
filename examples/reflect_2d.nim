# xylem:job xylem:math.reflect_2d
# xylem:function reflect_2d_nim

proc reflect_2d_nim*(vx, vy, nx, ny: float): (float, float) =
  let d = vx * nx + vy * ny
  (vx - 2.0 * d * nx, vy - 2.0 * d * ny)
