-- xylem:job xylem:math.cbrt
-- xylem:function cbrt_lua

-- Python math.copysign: magnitude of m, sign bit of s.
local function copysign(m, s)
  local a = math.abs(m) + 0.0
  if s < 0 or (s == 0 and 1 / s < 0) then
    return -a
  end
  return a
end

function cbrt_lua(x)
  return copysign(math.abs(x) ^ (1 / 3), x)
end
