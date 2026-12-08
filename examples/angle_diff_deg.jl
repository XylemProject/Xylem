# xylem:job xylem:math.angle_diff_deg
# xylem:function angle_diff_deg_jl

function angle_diff_deg_jl(a, b)
    d = mod(b - a + 180, 360) - 180
    if d == -180
        d = 180
    end
    return d
end
