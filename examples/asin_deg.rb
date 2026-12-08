# xylem:job xylem:math.asin_deg
# xylem:function asin_deg_rb

def asin_deg_rb(x)
  return nil if x < -1 || x > 1
  Math.asin(x) * (180.0 / Math::PI)
end
