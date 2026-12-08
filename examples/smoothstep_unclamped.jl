# xylem:job xylem:math.smoothstep_unclamped
# xylem:function smoothstep_unclamped_jl

function smoothstep_unclamped_jl(edge0, edge1, x)
    if edge0 == edge1
        return nothing
    end
    t = (x - edge0) / (edge1 - edge0)
    return t * t * (3 - 2 * t)
end
