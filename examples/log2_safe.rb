# xylem:job xylem:math.log2_safe
# xylem:function log2_safe_rb

def log2_safe_rb(x)
  return nil if !x.finite? || x <= 0
  Math.log2(x)
end
