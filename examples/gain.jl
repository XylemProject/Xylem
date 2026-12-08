# xylem:job xylem:math.gain
# xylem:function gain_jl

gain_jl(x) = x < 0.5 ? 0.5 * (2 * x)^0.5 : 1 - 0.5 * (2 * (1 - x))^0.5
