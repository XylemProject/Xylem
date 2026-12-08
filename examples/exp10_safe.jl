# xylem:job xylem:math.exp10_safe
# xylem:function exp10_safe_jl

function exp10_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    r = 10.0^float(x)
    if isinf(r)
        return nothing
    end
    return r
end
