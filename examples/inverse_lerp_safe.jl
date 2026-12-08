# xylem:job xylem:math.inverse_lerp_safe
# xylem:function inverse_lerp_safe_jl

function inverse_lerp_safe_jl(a, b, x)
    if !(isfinite(a) && isfinite(b) && isfinite(x))
        return nothing
    end
    if a == b
        return nothing
    end
    return (x - a) / (b - a)
end
