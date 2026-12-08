-- xylem:job xylem:math.bounce
-- xylem:function bounce_lua

function bounce_lua(x)
  return 1 - math.abs((x % 2) - 1)
end
