# xylem:job xylem:math.smoothstep
# xylem:function smoothstep_jl

function smoothstep_jl(edge0, edge1, x)
    t = (x - edge0) / (edge1 - edge0)
    if t < 0
        t = 0
    end
    if t > 1
        t = 1
    end
    return t * t * (3 - 2 * t)
end
