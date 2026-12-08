# xylem:job xylem:physics.circle_circle
# xylem:function circle_circle_rb

def circle_circle_rb(c1x, c1y, r1, c2x, c2y, r2)
  dx = c2x - c1x
  dy = c2y - c1y
  reach = r1 + r2
  dx * dx + dy * dy <= reach * reach
end
