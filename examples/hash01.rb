# xylem:job xylem:math.hash01
# xylem:function hash01_rb

def hash01_rb(x)
  ((x * 0.1031) % 1).abs
end
