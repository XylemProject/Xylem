# xylem:job xylem:math.atan2_deg
# xylem:function atan2_deg_rb

def atan2_deg_rb(y, x)
  r = Math.atan2(y, x) * (180.0 / Math::PI)
  r += 360 if r <= -180
  r
end
