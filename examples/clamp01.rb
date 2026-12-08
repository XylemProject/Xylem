# xylem:job xylem:math.clamp01
# xylem:function clamp01_rb

def clamp01_rb(x)
  return 0 if x < 0
  return 1 if x > 1
  x
end
