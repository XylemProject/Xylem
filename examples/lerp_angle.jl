# xylem:job xylem:math.lerp_angle
# xylem:function lerp_angle_jl

function lerp_angle_jl(a, b, t)
    d = mod(b - a + pi, 2 * pi) - pi
    return a + d * t
end
