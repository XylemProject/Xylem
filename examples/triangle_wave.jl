# xylem:job xylem:math.triangle_wave
# xylem:function triangle_wave_jl

triangle_wave_jl(x) = 1 - abs(2 * mod(x, 1) - 1)
