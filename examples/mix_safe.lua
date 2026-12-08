-- xylem:job xylem:math.mix_safe
-- xylem:function mix_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function mix_safe_lua(a, b, t)
  if not (isfinite(a) and isfinite(b) and isfinite(t)) then
    return nil
  end
  return a + (b - a) * t
end
