# xylem:job xylem:math.tan_deg
# xylem:function tan_deg_jl

function tan_deg_jl(d)
    if mod(d, 180) == 90
        return nothing
    end
    return tan(deg2rad(d))
end
