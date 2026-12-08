# xylem:job xylem:math.hypot_safe
# xylem:function hypot_safe_jl

function hypot_safe_jl(a, b)
    if a === nothing || b === nothing
        return nothing
    end
    if !(isfinite(a) && isfinite(b))
        return nothing
    end
    return hypot(a, b)
end
