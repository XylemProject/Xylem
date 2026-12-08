# xylem:job xylem:physics.point_in_aabb
# xylem:function point_in_aabb_rb

def point_in_aabb_rb(px, py, ax, ay, aw, ah)
  ax <= px && px <= ax + aw && ay <= py && py <= ay + ah
end
