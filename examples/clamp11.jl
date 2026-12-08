# xylem:job xylem:math.clamp11
# xylem:function clamp11_jl

clamp11_jl(x) = x < -1 ? -1 : x > 1 ? 1 : x
