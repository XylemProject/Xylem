-- xylem:job xylem:math.saw_wave_safe
-- xylem:function saw_wave_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function saw_wave_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  return x - math.floor(x)
end
