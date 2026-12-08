# xylem:job xylem:math.atan_deg
# xylem:function atan_deg_jl

function atan_deg_jl(x)
    if !isfinite(x)
        return nothing
    end
    return rad2deg(atan(x))
end
