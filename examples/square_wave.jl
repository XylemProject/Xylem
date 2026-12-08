# xylem:job xylem:math.square_wave
# xylem:function square_wave_jl

square_wave_jl(x) = mod(x, 2) < 1 ? 1 : 0
