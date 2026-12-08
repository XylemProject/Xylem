-- xylem:job xylem:math.smootherstep
-- xylem:function smootherstep_lua

function smootherstep_lua(edge0, edge1, x)
  local t = (x - edge0) / (edge1 - edge0)
  if 0 <= t and t <= 1 then
    return t * t * t * (t * (t * 6 - 15) + 10)
  elseif t < 0 then
    return 0
  end
  return 1
end
