# xylem:job xylem:math.remap_safe
# xylem:function remap_safe_rb

def remap_safe_rb(x, in_min, in_max, out_min, out_max)
  return nil unless x.finite? && in_min.finite? && in_max.finite? && out_min.finite? && out_max.finite?
  return nil if in_min == in_max
  out_min + ((out_max - out_min) * (x - in_min)).fdiv(in_max - in_min)
end
