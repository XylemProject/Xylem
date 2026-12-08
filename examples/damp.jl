# xylem:job xylem:math.damp
# xylem:function damp_jl

damp_jl(current, target, rate, dt) = current + (target - current) * (1 - exp(-rate * dt))
