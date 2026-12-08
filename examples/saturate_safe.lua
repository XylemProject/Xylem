-- xylem:job xylem:math.saturate_safe
-- xylem:function saturate_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function saturate_safe_lua(value)
  if not (isfinite(value)) then
    return nil
  end
  if value < 0 then
    return 0
  end
  if value > 1 then
    return 1
  end
  return value
end
