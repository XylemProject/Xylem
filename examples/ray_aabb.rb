# xylem:job xylem:physics.ray_aabb
# xylem:function ray_aabb_rb

def ray_aabb_rb(rx, ry, rdx, rdy, ax, ay, aw, ah)
  t_min = 0.0
  t_max = Float::INFINITY
  if rdx == 0
    return -1.0 if rx < ax || rx > ax + aw
  else
    t1 = (ax - rx).fdiv(rdx)
    t2 = (ax + aw - rx).fdiv(rdx)
    t1, t2 = t2, t1 if t1 > t2
    t_min = t1 if t1 > t_min
    t_max = t2 if t2 < t_max
    return -1.0 if t_min > t_max
  end
  if rdy == 0
    return -1.0 if ry < ay || ry > ay + ah
  else
    t1 = (ay - ry).fdiv(rdy)
    t2 = (ay + ah - ry).fdiv(rdy)
    t1, t2 = t2, t1 if t1 > t2
    t_min = t1 if t1 > t_min
    t_max = t2 if t2 < t_max
    return -1.0 if t_min > t_max
  end
  t_min
end
