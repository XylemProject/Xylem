# xylem:job xylem:math.clamp11
# xylem:function clamp11_rb

def clamp11_rb(x)
  return -1 if x < -1
  return 1 if x > 1
  x
end
