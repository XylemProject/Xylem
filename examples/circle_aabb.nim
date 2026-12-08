# xylem:job xylem:physics.circle_aabb
# xylem:function circle_aabb_nim

proc circle_aabb_nim*(cx, cy, cr, ax, ay, aw, ah: float): bool =
  let nearest_x = min(max(cx, ax), ax + aw)
  let nearest_y = min(max(cy, ay), ay + ah)
  let dx = cx - nearest_x
  let dy = cy - nearest_y
  dx * dx + dy * dy <= cr * cr
