# xylem:job xylem:math.snap
# xylem:function snap_jl

snap_jl(x, step) = fld(x + step / 2, step) * step
