-- xylem:job xylem:math.pow_safe
-- xylem:function pow_safe_lua

-- Python ** : exact integer power for an integer base and a non-negative integer exponent, else float pow.
local function pypow(a, b)
  if math.type(a) == "integer" and math.type(b) == "integer" and b >= 0 then
    local result, base, e = 1, a, b
    while e > 0 do
      if e & 1 == 1 then
        result = result * base
      end
      base = base * base
      e = e >> 1
    end
    return result
  end
  return a ^ b
end

function pow_safe_lua(base, exponent)
  local e = exponent + 0.0  -- float(exponent).is_integer()
  local is_integer = e == e and e ~= math.huge and e ~= -math.huge and e == math.floor(e)
  if base < 0 and not is_integer then
    return 0.0
  end
  return pypow(base, exponent)
end
