-- xylem:job xylem:math.normalize_3d
-- xylem:function normalize_3d_lua

function normalize_3d_lua(x, y, z)
  local length = math.sqrt(x * x + y * y + z * z)
  if length == 0 then
    return 0.0, 0.0, 0.0
  end
  return x / length, y / length, z / length
end
