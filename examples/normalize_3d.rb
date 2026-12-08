# xylem:job xylem:math.normalize_3d
# xylem:function normalize_3d_rb

def normalize_3d_rb(x, y, z)
  length = Math.sqrt(x * x + y * y + z * z)
  return [0.0, 0.0, 0.0] if length == 0
  [x.fdiv(length), y.fdiv(length), z.fdiv(length)]
end
