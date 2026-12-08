# xylem:job xylem:math.log1p
# xylem:function log1p_jl

function log1p_jl(x)
    if !isfinite(x) || x <= -1
        return nothing
    end
    return log1p(float(x))
end
