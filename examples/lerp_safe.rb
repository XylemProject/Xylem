# xylem:job xylem:math.lerp_safe
# xylem:function lerp_safe_rb

def lerp_safe_rb(start, stop, t)
  return nil unless start.finite? && stop.finite? && t.finite?
  start + (stop - start) * t
end
