-- xylem:job xylem:math.round_to
-- xylem:function round_to_lua

-- Python // : integer floor division for two integers, else CPython's float floor division.
local function floordiv(a, b)
  if math.type(a) == "integer" and math.type(b) == "integer" then
    return a // b
  end
  a, b = a + 0.0, b + 0.0
  if b == 0 then
    error("float floor division by zero")
  end
  local mod = math.fmod(a, b)
  local div = (a - mod) / b
  if mod ~= 0 and ((b < 0) ~= (mod < 0)) then
    div = div - 1.0
  end
  if div ~= 0 then
    local fl = math.floor(div) + 0.0
    if div - fl > 0.5 then
      fl = fl + 1.0
    end
    return fl
  end
  if a / b < 0 then
    return -0.0
  end
  return 0.0
end

function round_to_lua(x, step)
  return floordiv(x + step / 2, step) * step
end
