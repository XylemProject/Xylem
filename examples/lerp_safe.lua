-- xylem:job xylem:math.lerp_safe
-- xylem:function lerp_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function lerp_safe_lua(start, stop, t)
  if not (isfinite(start) and isfinite(stop) and isfinite(t)) then
    return nil
  end
  return start + (stop - start) * t
end
