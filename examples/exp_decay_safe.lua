-- xylem:job xylem:math.exp_decay_safe
-- xylem:function exp_decay_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function exp_decay_safe_lua(value, rate, t)
  if not (isfinite(value) and isfinite(rate) and isfinite(t)) then
    return nil
  end
  if t < 0 then
    return nil
  end
  return value * math.exp(-rate * t)
end
