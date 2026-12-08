-- xylem:job xylem:math.damp_safe
-- xylem:function damp_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function damp_safe_lua(current, target, rate, dt)
  if not (isfinite(current) and isfinite(target) and isfinite(rate) and isfinite(dt)) then
    return nil
  end
  if dt <= 0 then
    return nil
  end
  return current + (target - current) * (1 - math.exp(-rate * dt))
end
