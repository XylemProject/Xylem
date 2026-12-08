-- xylem:job xylem:math.wrap_degrees
-- xylem:function wrap_degrees_lua

function wrap_degrees_lua(d)
  return (d + 180) % 360 - 180
end
