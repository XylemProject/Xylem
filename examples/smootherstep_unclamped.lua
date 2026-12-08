-- xylem:job xylem:math.smootherstep_unclamped
-- xylem:function smootherstep_unclamped_lua

function smootherstep_unclamped_lua(edge0, edge1, x)
  if edge0 == edge1 then
    return nil
  end
  local t = (x - edge0) / (edge1 - edge0)
  return t * t * t * (t * (t * 6 - 15) + 10)
end
