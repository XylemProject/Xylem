# xylem:job xylem:math.hypot_deg
# xylem:function hypot_deg_rb

def hypot_deg_rb(a, b)
  h = Math.hypot(a, b)
  return nil if h == 0
  Math.asin(a.fdiv(h)) * (180.0 / Math::PI)
end
