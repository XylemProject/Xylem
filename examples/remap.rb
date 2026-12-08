# xylem:job xylem:math.remap
# xylem:function remap_rb

def remap_rb(x, in_min, in_max, out_min, out_max)
  (x - in_min).fdiv(in_max - in_min) * (out_max - out_min) + out_min
end
