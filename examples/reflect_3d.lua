-- xylem:job xylem:math.reflect_3d
-- xylem:function reflect_3d_lua

function reflect_3d_lua(vx, vy, vz, nx, ny, nz)
  local d = vx * nx + vy * ny + vz * nz
  return vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz
end
