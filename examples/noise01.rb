# xylem:job xylem:math.noise01
# xylem:function noise01_rb

def noise01_rb(x)
  ((x * 12.9898) % 1).abs
end
