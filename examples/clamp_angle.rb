# xylem:job xylem:math.clamp_angle
# xylem:function clamp_angle_rb

def clamp_angle_rb(a, lo, hi)
  span = (hi - lo) % 360
  off = (a - lo) % 360
  return (lo + off) % 360 if off <= span
  return hi % 360 if off - span <= 360 - off
  lo % 360
end
