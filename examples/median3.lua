-- xylem:job xylem:math.median3
-- xylem:function median3_lua

function median3_lua(x, y, z)
  if x > y then
    x, y = y, x
  end
  if y > z then
    y, z = z, y
  end
  if x > y then
    x, y = y, x
  end
  return y
end
