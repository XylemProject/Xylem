-- xylem:job xylem:math.exp2_safe
-- xylem:function exp2_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function exp2_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  local r = 2.0 ^ x  -- math.pow(2.0, x)
  if r == math.huge then
    return nil  -- OverflowError
  end
  return r
end
