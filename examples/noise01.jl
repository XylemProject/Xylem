# xylem:job xylem:math.noise01
# xylem:function noise01_jl

noise01_jl(x) = abs(mod(x * 12.9898, 1))
