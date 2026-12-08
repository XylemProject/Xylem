# xylem:job xylem:math.inverse_lerp_unclamped
# xylem:function inverse_lerp_unclamped_rb

def inverse_lerp_unclamped_rb(a, b, x)
  return nil if a == b
  (x - a).fdiv(b - a)
end
