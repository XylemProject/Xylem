# xylem:job xylem:math.triangle_wave_safe
# xylem:function triangle_wave_safe_rb

def triangle_wave_safe_rb(x)
  return nil unless x.finite?
  1 - (2 * (x % 1) - 1).abs
end
