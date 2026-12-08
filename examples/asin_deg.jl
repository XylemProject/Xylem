# xylem:job xylem:math.asin_deg
# xylem:function asin_deg_jl

function asin_deg_jl(x)
    if x < -1 || x > 1
        return nothing
    end
    return rad2deg(asin(x))
end
