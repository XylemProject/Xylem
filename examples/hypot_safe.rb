# xylem:job xylem:math.hypot_safe
# xylem:function hypot_safe_rb

def hypot_safe_rb(a, b)
  return nil if a.nil? || b.nil?
  return nil unless a.finite? && b.finite?
  Math.hypot(a, b)
end
