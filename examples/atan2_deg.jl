# xylem:job xylem:math.atan2_deg
# xylem:function atan2_deg_jl

function atan2_deg_jl(y, x)
    r = rad2deg(atan(y, x))
    if r <= -180
        r += 360
    end
    return r
end
