# xylem:job xylem:math.log10_safe
# xylem:function log10_safe_jl

function log10_safe_jl(x)
    if !isfinite(x) || x <= 0
        return nothing
    end
    return log10(x)
end
