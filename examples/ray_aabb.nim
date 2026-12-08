# xylem:job xylem:physics.ray_aabb
# xylem:function ray_aabb_nim

proc ray_aabb_nim*(rx, ry, rdx, rdy, ax, ay, aw, ah: float): float =
  var t_min = 0.0
  var t_max = Inf
  if rdx == 0.0:
    if rx < ax or rx > ax + aw:
      return -1.0
  else:
    var t1 = (ax - rx) / rdx
    var t2 = (ax + aw - rx) / rdx
    if t1 > t2:
      swap(t1, t2)
    t_min = max(t_min, t1)
    t_max = min(t_max, t2)
    if t_min > t_max:
      return -1.0
  if rdy == 0.0:
    if ry < ay or ry > ay + ah:
      return -1.0
  else:
    var t1 = (ay - ry) / rdy
    var t2 = (ay + ah - ry) / rdy
    if t1 > t2:
      swap(t1, t2)
    t_min = max(t_min, t1)
    t_max = min(t_max, t2)
    if t_min > t_max:
      return -1.0
  t_min
