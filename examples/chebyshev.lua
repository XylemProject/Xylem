-- xylem:job xylem:math.chebyshev
-- xylem:function chebyshev_lua

function chebyshev_lua(x1, y1, x2, y2)
  return math.max(math.abs(x2 - x1), math.abs(y2 - y1))
end
