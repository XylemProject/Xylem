# xylem:job xylem:math.log10_safe
# xylem:function log10_safe_rb

def log10_safe_rb(x)
  return nil if !x.finite? || x <= 0
  Math.log10(x)
end
