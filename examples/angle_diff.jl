# xylem:job xylem:math.angle_diff
# xylem:function angle_diff_jl

angle_diff_jl(a, b) = mod(b - a + pi, 2 * pi) - pi
