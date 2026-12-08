# xylem:job xylem:math.hypot3_safe
# xylem:function hypot3_safe_jl

function hypot3_safe_jl(a, b, c)
    if a === nothing || b === nothing || c === nothing
        return nothing
    end
    if !(isfinite(a) && isfinite(b) && isfinite(c))
        return nothing
    end
    return sqrt(a * a + b * b + c * c)
end
