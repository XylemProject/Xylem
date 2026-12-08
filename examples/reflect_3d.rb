# xylem:job xylem:math.reflect_3d
# xylem:function reflect_3d_rb

def reflect_3d_rb(vx, vy, vz, nx, ny, nz)
  d = vx * nx + vy * ny + vz * nz
  [vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz]
end
