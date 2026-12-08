# xylem:job xylem:math.wrap_degrees_safe
# xylem:function wrap_degrees_safe_rb

def wrap_degrees_safe_rb(d)
  return nil unless d.finite?
  (d + 180) % 360 - 180
end
