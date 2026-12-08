# xylem:job xylem:math.step
# xylem:function step_jl

function step_jl(edge, x)
    if x < edge
        return 0
    end
    return 1
end
