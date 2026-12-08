# xylem:job xylem:math.clamp01
# xylem:function clamp01_jl

clamp01_jl(x) = x < 0 ? 0 : x > 1 ? 1 : x
