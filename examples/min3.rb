# xylem:job xylem:math.min3
# xylem:function min3_rb

def min3_rb(x, y, z)
  m = x <= y ? x : y
  m <= z ? m : z
end
