# xylem:job xylem:physics.circle_circle
# xylem:function circle_circle_nim

proc circle_circle_nim*(c1x, c1y, r1, c2x, c2y, r2: float): bool =
  let dx = c2x - c1x
  let dy = c2y - c1y
  let reach = r1 + r2
  dx * dx + dy * dy <= reach * reach
