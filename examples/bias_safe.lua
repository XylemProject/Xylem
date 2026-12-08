-- xylem:job xylem:math.bias_safe
-- xylem:function bias_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function bias_safe_lua(x, bias)
  if not (isfinite(x) and isfinite(bias)) then
    return nil
  end
  return x ^ (math.log(bias) / math.log(0.5))
end
