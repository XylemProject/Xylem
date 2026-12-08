-- xylem:job xylem:math.max3
-- xylem:function max3_lua

function max3_lua(x, y, z)
  local m = y
  if x >= y then
    m = x
  end
  if m >= z then
    return m
  end
  return z
end
