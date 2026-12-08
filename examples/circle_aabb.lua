-- xylem:job xylem:physics.circle_aabb
-- xylem:function circle_aabb_lua

function circle_aabb_lua(cx, cy, cr, ax, ay, aw, ah)
  local nearest_x = math.min(math.max(cx, ax), ax + aw)
  local nearest_y = math.min(math.max(cy, ay), ay + ah)
  local dx = cx - nearest_x
  local dy = cy - nearest_y
  return dx * dx + dy * dy <= cr * cr
end
