# xylem:job xylem:math.smootherstep_safe
# xylem:function smootherstep_safe_jl

function smootherstep_safe_jl(edge0, edge1, x)
    if !(isfinite(edge0) && isfinite(edge1) && isfinite(x))
        return nothing
    end
    if edge0 == edge1
        return nothing
    end
    t = (x - edge0) / (edge1 - edge0)
    if t < 0
        return 0.0
    end
    if t > 1
        return 1.0
    end
    return t * t * t * (t * (t * 6 - 15) + 10)
end
