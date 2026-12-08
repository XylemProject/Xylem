-- xylem:job xylem:math.exp2
-- xylem:function exp2_lua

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

function exp2_lua(x)
  return pypow(2, x)
end
