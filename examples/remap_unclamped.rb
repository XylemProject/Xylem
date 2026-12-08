# xylem:job xylem:math.remap_unclamped
# xylem:function remap_unclamped_rb

def remap_unclamped_rb(x, in_min, in_max, out_min, out_max)
  return nil if in_min == in_max
  out_min + ((out_max - out_min) * (x - in_min)).fdiv(in_max - in_min)
end
