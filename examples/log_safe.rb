# xylem:job xylem:math.log_safe
# xylem:function log_safe_rb

def log_safe_rb(x)
  return nil if !x.finite? || x <= 0
  Math.log(x)
end
