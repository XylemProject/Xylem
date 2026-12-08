# xylem:job xylem:math.saturate_safe
# xylem:function saturate_safe_rb

def saturate_safe_rb(value)
  return nil unless value.finite?
  return 0 if value < 0
  return 1 if value > 1
  value
end
