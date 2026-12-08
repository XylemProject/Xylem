-- xylem:job xylem:physics.circle_circle
-- xylem:function circle_circle_lua

function circle_circle_lua(c1x, c1y, r1, c2x, c2y, r2)
  local dx = c2x - c1x
  local dy = c2y - c1y
  local reach = r1 + r2
  return dx * dx + dy * dy <= reach * reach
end
