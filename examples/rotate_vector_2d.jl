# xylem:job xylem:math.rotate_vector_2d
# xylem:function rotate_vector_2d_jl

function rotate_vector_2d_jl(vx, vy, angle_radians)
    c = cos(float(angle_radians))
    s = sin(float(angle_radians))
    return (vx * c - vy * s, vx * s + vy * c)
end
