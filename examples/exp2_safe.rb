# xylem:job xylem:math.exp2_safe
# xylem:function exp2_safe_rb

def exp2_safe_rb(x)
  return nil unless x.finite?
  r = 2.0**x.to_f
  return nil if r.infinite?
  r
end
