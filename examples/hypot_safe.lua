-- xylem:job xylem:math.hypot_safe
-- xylem:function hypot_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

-- Python math.hypot for two finite values.
local function hypot(a, b)
  return math.sqrt(a * a + b * b)
end

function hypot_safe_lua(a, b)
  if a == nil or b == nil then
    return nil
  end
  if not (isfinite(a) and isfinite(b)) then
    return nil
  end
  return hypot(a, b)
end
