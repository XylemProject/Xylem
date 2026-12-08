# xylem:job xylem:math.smootherstep_unclamped
# xylem:function smootherstep_unclamped_jl

function smootherstep_unclamped_jl(edge0, edge1, x)
    if edge0 == edge1
        return nothing
    end
    t = (x - edge0) / (edge1 - edge0)
    return t * t * t * (t * (t * 6 - 15) + 10)
end
