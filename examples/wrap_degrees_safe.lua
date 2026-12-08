-- xylem:job xylem:math.wrap_degrees_safe
-- xylem:function wrap_degrees_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function wrap_degrees_safe_lua(d)
  if not (isfinite(d)) then
    return nil
  end
  return (d + 180) % 360 - 180
end
