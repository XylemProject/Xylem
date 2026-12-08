# xylem:job xylem:math.atan_deg
# xylem:function atan_deg_rb

def atan_deg_rb(x)
  return nil unless x.finite?
  Math.atan(x) * (180.0 / Math::PI)
end
