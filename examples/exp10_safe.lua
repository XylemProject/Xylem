-- xylem:job xylem:math.exp10_safe
-- xylem:function exp10_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function exp10_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  local r = 10.0 ^ x  -- math.pow(10.0, x)
  if r == math.huge then
    return nil  -- OverflowError
  end
  return r
end
