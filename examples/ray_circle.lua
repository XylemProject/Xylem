-- xylem:job xylem:physics.ray_circle
-- xylem:function ray_circle_lua

function ray_circle_lua(rx, ry, rdx, rdy, cx, cy, cr)
  local fx = rx - cx
  local fy = ry - cy
  local c = fx * fx + fy * fy - cr * cr
  if c <= 0 then
    return 0.0
  end
  local a = rdx * rdx + rdy * rdy
  if a == 0 then
    return -1.0
  end
  local b = fx * rdx + fy * rdy
  local disc = b * b - a * c
  if disc < 0 then
    return -1.0
  end
  local t = (-b - math.sqrt(disc)) / a
  if t < 0 then
    return -1.0
  end
  return t
end
