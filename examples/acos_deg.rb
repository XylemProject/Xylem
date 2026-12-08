# xylem:job xylem:math.acos_deg
# xylem:function acos_deg_rb

def acos_deg_rb(x)
  return nil if x < -1 || x > 1
  Math.acos(x) * (180.0 / Math::PI)
end
