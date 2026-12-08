-- xylem:job xylem:math.manhattan_safe
-- xylem:function manhattan_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function manhattan_safe_lua(x1, y1, x2, y2)
  if x1 == nil or y1 == nil or x2 == nil or y2 == nil then
    return nil
  end
  if not (isfinite(x1) and isfinite(y1) and isfinite(x2) and isfinite(y2)) then
    return nil
  end
  return math.abs(x2 - x1) + math.abs(y2 - y1)
end
