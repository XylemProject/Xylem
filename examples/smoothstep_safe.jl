# xylem:job xylem:math.smoothstep_safe
# xylem:function smoothstep_safe_jl

function smoothstep_safe_jl(edge0, edge1, x)
    if !(isfinite(edge0) && isfinite(edge1) && isfinite(x))
        return nothing
    end
    if edge0 == edge1
        return nothing
    end
    t = (x - edge0) / (edge1 - edge0)
    if t < 0
        t = 0
    end
    if t > 1
        t = 1
    end
    return t * t * (3 - 2 * t)
end
