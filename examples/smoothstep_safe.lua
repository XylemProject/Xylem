-- xylem:job xylem:math.smoothstep_safe
-- xylem:function smoothstep_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function smoothstep_safe_lua(edge0, edge1, x)
  if not (isfinite(edge0) and isfinite(edge1) and isfinite(x)) then
    return nil
  end
  if edge0 == edge1 then
    return nil
  end
  local t = (x - edge0) / (edge1 - edge0)
  if t < 0 then
    t = 0
  end
  if t > 1 then
    t = 1
  end
  return t * t * (3 - 2 * t)
end
