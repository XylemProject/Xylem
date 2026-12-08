# xylem:job xylem:math.square_wave_1
# xylem:function square_wave_1_jl

square_wave_1_jl(x) = mod(x, 1) < 0.5 ? 1 : 0
