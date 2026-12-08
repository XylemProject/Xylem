# xylem:job xylem:math.gain_safe
# xylem:function gain_safe_jl

function gain_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    return x < 0.5 ? 0.5 * (2 * x)^0.5 : 1 - 0.5 * (2 * (1 - x))^0.5
end
