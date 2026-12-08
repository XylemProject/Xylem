-- xylem:job xylem:physics.ray_aabb
-- xylem:function ray_aabb_lua

function ray_aabb_lua(rx, ry, rdx, rdy, ax, ay, aw, ah)
  local t_min = 0.0
  local t_max = math.huge
  if rdx == 0 then
    if rx < ax or rx > ax + aw then
      return -1.0
    end
  else
    local t1 = (ax - rx) / rdx
    local t2 = (ax + aw - rx) / rdx
    if t1 > t2 then
      t1, t2 = t2, t1
    end
    t_min = math.max(t_min, t1)
    t_max = math.min(t_max, t2)
    if t_min > t_max then
      return -1.0
    end
  end
  if rdy == 0 then
    if ry < ay or ry > ay + ah then
      return -1.0
    end
  else
    local t1 = (ay - ry) / rdy
    local t2 = (ay + ah - ry) / rdy
    if t1 > t2 then
      t1, t2 = t2, t1
    end
    t_min = math.max(t_min, t1)
    t_max = math.min(t_max, t2)
    if t_min > t_max then
      return -1.0
    end
  end
  return t_min
end
