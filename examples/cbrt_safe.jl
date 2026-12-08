# xylem:job xylem:math.cbrt_safe
# xylem:function cbrt_safe_jl

function cbrt_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    return copysign(abs(x)^(1 / 3), x)
end
