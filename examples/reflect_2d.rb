# xylem:job xylem:math.reflect_2d
# xylem:function reflect_2d_rb

def reflect_2d_rb(vx, vy, nx, ny)
  d = vx * nx + vy * ny
  [vx - 2 * d * nx, vy - 2 * d * ny]
end
