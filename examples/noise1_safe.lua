-- xylem:job xylem:math.noise1_safe
-- xylem:function noise1_safe_lua

local function isfinite(v)
  return v == v and v ~= math.huge and v ~= -math.huge
end

function noise1_safe_lua(x)
  if not (isfinite(x)) then
    return nil
  end
  local i = math.floor(x)
  local f = x - i
  local a = ((i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF
  local b = (((i + 1) * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF
  local u = f * f * (3 - 2 * f)
  return a + (b - a) * u
end
