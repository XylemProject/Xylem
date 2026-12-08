-- xylem:job xylem:math.approx_equal
-- xylem:function approx_equal_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function approx_equal_lua(x, y, eps)
  if not (isfinite(x) and isfinite(y) and isfinite(eps)) or eps < 0 then
    return nil
  end
  return math.abs(x - y) <= eps
end
