-- xylem:job xylem:math.dist_safe
-- xylem:function dist_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

-- Python math.hypot for two finite values.
local function hypot(a, b)
  return math.sqrt(a * a + b * b)
end

function dist_safe_lua(x1, y1, x2, y2)
  if x1 == nil or y1 == nil or x2 == nil or y2 == nil then
    return nil
  end
  if not (isfinite(x1) and isfinite(y1) and isfinite(x2) and isfinite(y2)) then
    return nil
  end
  return hypot(x2 - x1, y2 - y1)
end
