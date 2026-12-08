# xylem:job xylem:math.cbrt
# xylem:function cbrt_jl

cbrt_jl(x) = copysign(abs(x)^(1 / 3), x)
