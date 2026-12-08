# xylem:job xylem:math.ceil_to
# xylem:function ceil_to_jl

ceil_to_jl(x, step) = fld(x + step - 1, step) * step
