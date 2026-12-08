-- xylem:job xylem:math.rotate_vector_2d
-- xylem:function rotate_vector_2d_lua

function rotate_vector_2d_lua(vx, vy, angle_radians)
  local c = math.cos(angle_radians)
  local s = math.sin(angle_radians)
  return vx * c - vy * s, vx * s + vy * c
end
