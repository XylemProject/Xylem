# xylem:job xylem:math.wrap_degrees
# xylem:function wrap_degrees_jl

wrap_degrees_jl(d) = mod(d + 180, 360) - 180
