# xylem:job xylem:math.exp10_safe
# xylem:function exp10_safe_rb

def exp10_safe_rb(x)
  return nil unless x.finite?
  r = 10.0**x.to_f
  return nil if r.infinite?
  r
end
