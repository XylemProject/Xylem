# xylem:job xylem:math.quantize
# xylem:function quantize_jl

quantize_jl(x, step) = fld(x / step, 1) * step
