-- xylem:job xylem:math.normalize_2d
-- xylem:function normalize_2d_lua

function normalize_2d_lua(x, y)
  local length = math.sqrt(x * x + y * y)
  if length == 0 then
    return 0.0, 0.0
  end
  return x / length, y / length
end
