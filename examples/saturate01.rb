# xylem:job xylem:math.saturate01
# xylem:function saturate01_rb

def saturate01_rb(x)
  m = x > 0 ? x : 0
  m < 1 ? m : 1
end
