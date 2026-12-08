# xylem:job xylem:math.square_wave_safe
# xylem:function square_wave_safe_rb

def square_wave_safe_rb(x)
  return nil unless x.finite?
  (x % 2) < 1 ? 1 : 0
end
