# xylem:job xylem:math.manhattan_safe
# xylem:function manhattan_safe_rb

def manhattan_safe_rb(x1, y1, x2, y2)
  return nil if x1.nil? || y1.nil? || x2.nil? || y2.nil?
  return nil unless x1.finite? && y1.finite? && x2.finite? && y2.finite?
  (x2 - x1).abs + (y2 - y1).abs
end
