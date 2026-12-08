# xylem:job xylem:math.smooth_min
# xylem:function smooth_min_rb

def smooth_min_rb(a, b, k)
  m = b < a ? b : a
  return m if k <= 0
  v = k - (a - b).abs
  h = (0 > v ? 0 : v).fdiv(k)
  m - h * h * k * 0.25
end
