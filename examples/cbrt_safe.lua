-- xylem:job xylem:math.cbrt_safe
-- xylem:function cbrt_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

-- Python math.copysign: magnitude of m, sign bit of s.
local function copysign(m, s)
  local a = math.abs(m) + 0.0
  if s < 0 or (s == 0 and 1 / s < 0) then
    return -a
  end
  return a
end

function cbrt_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  return copysign(math.abs(x) ^ (1 / 3), x)
end
