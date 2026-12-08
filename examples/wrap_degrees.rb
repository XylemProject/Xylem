# xylem:job xylem:math.wrap_degrees
# xylem:function wrap_degrees_rb

def wrap_degrees_rb(d)
  (d + 180) % 360 - 180
end
