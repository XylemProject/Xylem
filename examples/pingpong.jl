# xylem:job xylem:math.pingpong
# xylem:function pingpong_jl

pingpong_jl(x, len) = abs(mod(x, 2 * len) - len)
