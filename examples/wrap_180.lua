-- xylem:job xylem:math.wrap_180
-- xylem:function wrap_180_lua

function wrap_180_lua(d)
  local r = d % 360
  if r > 180 then
    r = r - 360
  end
  return r
end
