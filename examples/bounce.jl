# xylem:job xylem:math.bounce
# xylem:function bounce_jl

bounce_jl(x) = 1 - abs(mod(x, 2) - 1)
