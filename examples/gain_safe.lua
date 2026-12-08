-- xylem:job xylem:math.gain_safe
-- xylem:function gain_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function gain_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  if x < 0.5 then
    return 0.5 * (2 * x) ^ 0.5
  end
  return 1 - 0.5 * (2 * (1 - x)) ^ 0.5
end
