# xylem:job xylem:math.wrap_angle
# xylem:function wrap_angle_jl

wrap_angle_jl(a) = mod(a + pi, 2 * pi) - pi
