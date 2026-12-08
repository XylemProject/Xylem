# xylem:job xylem:math.angle_lerp_deg
# xylem:function angle_lerp_deg_jl

function angle_lerp_deg_jl(a, b, t)
    diff = mod(b - a + 180, 360) - 180
    return mod(a + diff * t, 360)
end
