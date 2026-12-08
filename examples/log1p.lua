-- xylem:job xylem:math.log1p
-- xylem:function log1p_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

-- Python math.log1p (Lua has none): Kahan's accurate form.
local function log1p(x)
  x = x + 0.0
  local u = 1.0 + x
  if u == 1.0 then
    return x
  end
  return math.log(u) * x / (u - 1.0)
end

function log1p_lua(x)
  if not isfinite(x) or x <= -1 then
    return nil
  end
  return log1p(x)
end
