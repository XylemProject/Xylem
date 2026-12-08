# xylem:job xylem:math.max3
# xylem:function max3_rb

def max3_rb(x, y, z)
  m = x >= y ? x : y
  m >= z ? m : z
end
