# xylem:job xylem:physics.ray_circle
# xylem:function ray_circle_rb

def ray_circle_rb(rx, ry, rdx, rdy, cx, cy, cr)
  fx = rx - cx
  fy = ry - cy
  c = fx * fx + fy * fy - cr * cr
  return 0.0 if c <= 0
  a = rdx * rdx + rdy * rdy
  return -1.0 if a == 0
  b = fx * rdx + fy * rdy
  disc = b * b - a * c
  return -1.0 if disc < 0
  t = (-b - Math.sqrt(disc)).fdiv(a)
  return -1.0 if t < 0
  t
end
