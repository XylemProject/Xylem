# xylem:job xylem:math.log2_safe
# xylem:function log2_safe_jl

function log2_safe_jl(x)
    if !isfinite(x) || x <= 0
        return nothing
    end
    return log2(x)
end
