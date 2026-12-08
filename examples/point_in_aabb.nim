# xylem:job xylem:physics.point_in_aabb
# xylem:function point_in_aabb_nim

proc point_in_aabb_nim*(px, py, ax, ay, aw, ah: float): bool =
  ax <= px and px <= ax + aw and ay <= py and py <= ay + ah
