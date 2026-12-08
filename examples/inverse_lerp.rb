# xylem:job xylem:math.inverse_lerp
# xylem:function inverse_lerp_rb

def inverse_lerp_rb(a, b, x)
  (x - a).fdiv(b - a)
end
