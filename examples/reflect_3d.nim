# xylem:job xylem:math.reflect_3d
# xylem:function reflect_3d_nim

proc reflect_3d_nim*(vx, vy, vz, nx, ny, nz: float): (float, float, float) =
  let d = vx * nx + vy * ny + vz * nz
  (vx - 2.0 * d * nx, vy - 2.0 * d * ny, vz - 2.0 * d * nz)
