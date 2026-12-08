# xylem:job xylem:math.exp_decay
# xylem:function exp_decay_jl

exp_decay_jl(value, rate, t) = value * exp(-rate * t)
