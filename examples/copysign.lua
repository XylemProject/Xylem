-- xylem:job xylem:math.copysign
-- xylem:function copysign_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function copysign_lua(x, y)
  if not (isfinite(x) and isfinite(y)) then
    return nil
  end
  if y < 0 then
    return -math.abs(x)
  end
  return math.abs(x)
end
