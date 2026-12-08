# xylem:job xylem:math.sqrt_safe
# xylem:function sqrt_safe_rb

def sqrt_safe_rb(x)
  return nil if x < 0
  Math.sqrt(x)
end
