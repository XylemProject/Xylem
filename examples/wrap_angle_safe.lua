-- xylem:job xylem:math.wrap_angle_safe
-- xylem:function wrap_angle_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function wrap_angle_safe_lua(a)
  if not (isfinite(a)) then
    return nil
  end
  return (a + math.pi) % (2 * math.pi) - math.pi
end
