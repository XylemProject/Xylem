# xylem:job xylem:math.sign_nonzero
# xylem:function sign_nonzero_jl

sign_nonzero_jl(x) = Int(x > 0) - Int(x < 0)
