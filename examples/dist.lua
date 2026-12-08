-- xylem:job xylem:math.dist
-- xylem:function dist_lua

-- Python math.hypot for two finite values.
local function hypot(a, b)
  return math.sqrt(a * a + b * b)
end

function dist_lua(x1, y1, x2, y2)
  return hypot(x2 - x1, y2 - y1)
end
