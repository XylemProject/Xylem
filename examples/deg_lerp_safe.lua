-- xylem:job xylem:math.deg_lerp_safe
-- xylem:function deg_lerp_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function deg_lerp_safe_lua(a, b, t)
  if not (isfinite(a) and isfinite(b) and isfinite(t)) then
    return nil
  end
  local d = (b - a + 180) % 360 - 180
  return a + d * t
end
