-- xylem:job xylem:math.smoothstep_unclamped
-- xylem:function smoothstep_unclamped_lua

function smoothstep_unclamped_lua(edge0, edge1, x)
  if edge0 == edge1 then
    return nil
  end
  local t = (x - edge0) / (edge1 - edge0)
  return t * t * (3 - 2 * t)
end
