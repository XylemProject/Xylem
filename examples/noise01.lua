-- xylem:job xylem:math.noise01
-- xylem:function noise01_lua

function noise01_lua(x)
  return math.abs((x * 12.9898) % 1)
end
