-- xylem:job xylem:math.remainder
-- xylem:function remainder_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

-- Python math.remainder (IEEE 754 remainder), CPython's exact fallback algorithm.
local function remainder(x, y)
  x, y = x + 0.0, y + 0.0
  local absx, absy = math.abs(x), math.abs(y)
  local m = math.fmod(absx, absy)
  local c = absy - m
  local r
  if m < c then
    r = m
  elseif m > c then
    r = -c
  else
    r = m - 2.0 * math.fmod(0.5 * (absx - m), absy)
  end
  if x < 0 or (x == 0 and 1 / x < 0) then
    return -r
  end
  return r
end

function remainder_lua(x, y)
  if not (isfinite(x) and isfinite(y)) or y == 0 then
    return nil
  end
  return remainder(x, y)
end
