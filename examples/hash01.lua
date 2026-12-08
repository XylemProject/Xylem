-- xylem:job xylem:math.hash01
-- xylem:function hash01_lua

function hash01_lua(x)
  return math.abs((x * 0.1031) % 1)
end
