-- xylem:job xylem:math.manhattan
-- xylem:function manhattan_lua

function manhattan_lua(x1, y1, x2, y2)
  return math.abs(x2 - x1) + math.abs(y2 - y1)
end
