-- xylem:job xylem:math.reflect_2d
-- xylem:function reflect_2d_lua

function reflect_2d_lua(vx, vy, nx, ny)
  local d = vx * nx + vy * ny
  return vx - 2 * d * nx, vy - 2 * d * ny
end
