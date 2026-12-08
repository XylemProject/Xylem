-- xylem:job xylem:math.inverse_lerp_safe
-- xylem:function inverse_lerp_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function inverse_lerp_safe_lua(a, b, x)
  if not (isfinite(a) and isfinite(b) and isfinite(x)) then
    return nil
  end
  if a == b then
    return nil
  end
  return (x - a) / (b - a)
end
