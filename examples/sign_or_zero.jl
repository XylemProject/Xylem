# xylem:job xylem:math.sign_or_zero
# xylem:function sign_or_zero_jl

sign_or_zero_jl(x) = x < 0 ? -1 : x > 0 ? 1 : 0
