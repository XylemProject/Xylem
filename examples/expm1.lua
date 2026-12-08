-- xylem:job xylem:math.expm1
-- xylem:function expm1_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

-- Python math.expm1 (Lua has none): Kahan's accurate form.
local function expm1(x)
  x = x + 0.0
  local u = math.exp(x)
  if u == 1.0 then
    return x
  end
  local um1 = u - 1.0
  if um1 == -1.0 then
    return -1.0
  end
  return um1 * x / math.log(u)
end

function expm1_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  return expm1(x)
end
