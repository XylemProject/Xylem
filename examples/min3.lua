-- xylem:job xylem:math.min3
-- xylem:function min3_lua

function min3_lua(x, y, z)
  local m = y
  if x <= y then
    m = x
  end
  if m <= z then
    return m
  end
  return z
end
