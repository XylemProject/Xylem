-- xylem:job xylem:math.smootherstep_safe
-- xylem:function smootherstep_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function smootherstep_safe_lua(edge0, edge1, x)
  if not (isfinite(edge0) and isfinite(edge1) and isfinite(x)) then
    return nil
  end
  if edge0 == edge1 then
    return nil
  end
  local t = (x - edge0) / (edge1 - edge0)
  if t < 0 then
    return 0.0
  end
  if t > 1 then
    return 1.0
  end
  return t * t * t * (t * (t * 6 - 15) + 10)
end
