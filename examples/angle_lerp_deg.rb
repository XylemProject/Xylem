# xylem:job xylem:math.angle_lerp_deg
# xylem:function angle_lerp_deg_rb

def angle_lerp_deg_rb(a, b, t)
  diff = (b - a + 180) % 360 - 180
  (a + diff * t) % 360
end
