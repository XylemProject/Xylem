# xylem:job xylem:math.square_wave_1
# xylem:function square_wave_1_rb

def square_wave_1_rb(x)
  (x % 1) < 0.5 ? 1 : 0
end
