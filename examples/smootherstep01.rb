# xylem:job xylem:math.smootherstep01
# xylem:function smootherstep01_rb

def smootherstep01_rb(t)
  t * t * t * (t * (t * 6 - 15) + 10)
end
