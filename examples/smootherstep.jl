# xylem:job xylem:math.smootherstep
# xylem:function smootherstep_jl

function smootherstep_jl(edge0, edge1, x)
    t = (x - edge0) / (edge1 - edge0)
    return 0 <= t <= 1 ? t * t * t * (t * (t * 6 - 15) + 10) : t < 0 ? 0 : 1
end
