-- xylem:job xylem:physics.point_in_aabb
-- xylem:function point_in_aabb_lua

function point_in_aabb_lua(px, py, ax, ay, aw, ah)
  return ax <= px and px <= ax + aw and ay <= py and py <= ay + ah
end
