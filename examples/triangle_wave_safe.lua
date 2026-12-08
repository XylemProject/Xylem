-- xylem:job xylem:math.triangle_wave_safe
-- xylem:function triangle_wave_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function triangle_wave_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  return 1 - math.abs(2 * (x % 1) - 1)
end
