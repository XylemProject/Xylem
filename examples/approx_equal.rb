# xylem:job xylem:math.approx_equal
# xylem:function approx_equal_rb

def approx_equal_rb(x, y, eps)
  return nil if !(x.finite? && y.finite? && eps.finite?) || eps < 0
  (x - y).abs <= eps
end
