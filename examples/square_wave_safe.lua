-- xylem:job xylem:math.square_wave_safe
-- xylem:function square_wave_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function square_wave_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  if (x % 2) < 1 then
    return 1
  end
  return 0
end
