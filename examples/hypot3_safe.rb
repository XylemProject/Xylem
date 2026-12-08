# xylem:job xylem:math.hypot3_safe
# xylem:function hypot3_safe_rb

def hypot3_safe_rb(a, b, c)
  return nil if a.nil? || b.nil? || c.nil?
  return nil unless a.finite? && b.finite? && c.finite?
  Math.sqrt(a * a + b * b + c * c)
end
