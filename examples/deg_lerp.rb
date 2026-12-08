# xylem:job xylem:math.deg_lerp
# xylem:function deg_lerp_rb

def deg_lerp_rb(a, b, t)
  d = (b - a + 180) % 360 - 180
  a + d * t
end
