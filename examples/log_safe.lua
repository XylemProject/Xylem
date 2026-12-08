-- xylem:job xylem:math.log_safe
-- xylem:function log_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function log_safe_lua(x)
  if not isfinite(x) or x <= 0 then
    return nil
  end
  return math.log(x)
end
