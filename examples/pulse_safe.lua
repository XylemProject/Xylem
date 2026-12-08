-- xylem:job xylem:math.pulse_safe
-- xylem:function pulse_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function pulse_safe_lua(x, duty)
  if not (isfinite(x) and isfinite(duty)) then
    return nil
  end
  if duty <= 0 or duty >= 1 then
    return nil
  end
  if (x % 1) < duty then
    return 1
  end
  return 0
end
