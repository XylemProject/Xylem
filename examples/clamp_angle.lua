-- xylem:job xylem:math.clamp_angle
-- xylem:function clamp_angle_lua

function clamp_angle_lua(a, lo, hi)
  local span = (hi - lo) % 360
  local off = (a - lo) % 360
  if off <= span then
    return (lo + off) % 360
  end
  if off - span <= 360 - off then
    return hi % 360
  end
  return lo % 360
end
