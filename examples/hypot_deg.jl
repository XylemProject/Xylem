# xylem:job xylem:math.hypot_deg
# xylem:function hypot_deg_jl

function hypot_deg_jl(a, b)
    h = hypot(a, b)
    if h == 0
        return nothing
    end
    return rad2deg(asin(a / h))
end
