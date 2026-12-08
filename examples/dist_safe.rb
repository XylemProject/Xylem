# xylem:job xylem:math.dist_safe
# xylem:function dist_safe_rb

def dist_safe_rb(x1, y1, x2, y2)
  return nil if x1.nil? || y1.nil? || x2.nil? || y2.nil?
  return nil unless x1.finite? && y1.finite? && x2.finite? && y2.finite?
  Math.hypot(x2 - x1, y2 - y1)
end
