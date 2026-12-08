# xylem:job xylem:physics.point_in_circle
# xylem:function point_in_circle_nim

proc point_in_circle_nim*(px, py, cx, cy, cr: float): bool =
  let dx = px - cx
  let dy = py - cy
  dx * dx + dy * dy <= cr * cr
