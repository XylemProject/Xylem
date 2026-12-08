-- xylem:job xylem:math.diff
-- xylem:function diff_lua

function diff_lua(x, y)
  if x >= y then
    return x - y
  end
  return y - x
end
