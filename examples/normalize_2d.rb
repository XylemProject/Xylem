# xylem:job xylem:math.normalize_2d
# xylem:function normalize_2d_rb

def normalize_2d_rb(x, y)
  length = Math.sqrt(x * x + y * y)
  return [0.0, 0.0] if length == 0
  [x.fdiv(length), y.fdiv(length)]
end
