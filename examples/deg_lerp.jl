# xylem:job xylem:math.deg_lerp
# xylem:function deg_lerp_jl

function deg_lerp_jl(a, b, t)
    d = mod(b - a + 180, 360) - 180
    return a + d * t
end
