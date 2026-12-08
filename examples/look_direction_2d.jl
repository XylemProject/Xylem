# xylem:job xylem:math.look_direction_2d
# xylem:function look_direction_2d_jl

function look_direction_2d_jl(from_x, from_y, to_x, to_y)
    return atan(float(to_y - from_y), float(to_x - from_x))
end
