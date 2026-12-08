# xylem:job xylem:math.wrap_180
# xylem:function wrap_180_rb

def wrap_180_rb(d)
  r = d % 360
  r -= 360 if r > 180
  r
end
