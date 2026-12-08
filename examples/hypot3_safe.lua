-- xylem:job xylem:math.hypot3_safe
-- xylem:function hypot3_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function hypot3_safe_lua(a, b, c)
  if a == nil or b == nil or c == nil then
    return nil
  end
  if not (isfinite(a) and isfinite(b) and isfinite(c)) then
    return nil
  end
  return math.sqrt(a * a + b * b + c * c)
end
