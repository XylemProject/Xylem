-- xylem:job xylem:physics.point_in_circle
-- xylem:function point_in_circle_lua

function point_in_circle_lua(px, py, cx, cy, cr)
  local dx = px - cx
  local dy = py - cy
  return dx * dx + dy * dy <= cr * cr
end
