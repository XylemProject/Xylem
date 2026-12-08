-- xylem:job xylem:math.wrap_pi
-- xylem:function wrap_pi_lua

function wrap_pi_lua(a)
  local r = a % (2 * math.pi)
  if r > math.pi then
    r = r - 2 * math.pi
  end
  return r
end
