# xylem:job xylem:math.exp2_safe
# xylem:function exp2_safe_jl

function exp2_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    r = 2.0^float(x)
    if isinf(r)
        return nothing
    end
    return r
end
