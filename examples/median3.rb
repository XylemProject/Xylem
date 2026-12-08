# xylem:job xylem:math.median3
# xylem:function median3_rb

def median3_rb(x, y, z)
  x, y = y, x if x > y
  y, z = z, y if y > z
  x, y = y, x if x > y
  y
end
