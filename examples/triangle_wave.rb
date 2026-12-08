# xylem:job xylem:math.triangle_wave
# xylem:function triangle_wave_rb

def triangle_wave_rb(x)
  1 - (2 * (x % 1) - 1).abs
end
