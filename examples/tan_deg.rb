# xylem:job xylem:math.tan_deg
# xylem:function tan_deg_rb

def tan_deg_rb(d)
  return nil if d % 180 == 90
  Math.tan(d * (Math::PI / 180.0))
end
