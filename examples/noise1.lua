-- xylem:job xylem:math.noise1
-- xylem:function noise1_lua

function noise1_lua(x)
  local i = math.floor(x)
  local f = x - i
  local a = ((i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF
  local b = (((i + 1) * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF
  local u = f * f * (3 - 2 * f)
  return a + (b - a) * u
end
