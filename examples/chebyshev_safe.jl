# xylem:job xylem:math.chebyshev_safe
# xylem:function chebyshev_safe_jl

function chebyshev_safe_jl(x1, y1, x2, y2)
    if x1 === nothing || y1 === nothing || x2 === nothing || y2 === nothing
        return nothing
    end
    if !(isfinite(x1) && isfinite(y1) && isfinite(x2) && isfinite(y2))
        return nothing
    end
    return max(abs(x2 - x1), abs(y2 - y1))
end
