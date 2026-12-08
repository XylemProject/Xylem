# xylem:job xylem:math.chebyshev
# xylem:function chebyshev_rb

def chebyshev_rb(x1, y1, x2, y2)
  p = (x2 - x1).abs
  q = (y2 - y1).abs
  q > p ? q : p
end
