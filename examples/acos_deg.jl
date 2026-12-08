# xylem:job xylem:math.acos_deg
# xylem:function acos_deg_jl

function acos_deg_jl(x)
    if x < -1 || x > 1
        return nothing
    end
    return rad2deg(acos(x))
end
