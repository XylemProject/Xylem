# xylem:job xylem:math.angle_between_2d
# xylem:function angle_between_2d_jl

function angle_between_2d_jl(x1, y1, x2, y2)
    return atan(float(abs(x1 * y2 - y1 * x2)), float(x1 * x2 + y1 * y2))
end
