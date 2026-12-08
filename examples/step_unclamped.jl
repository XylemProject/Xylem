# xylem:job xylem:math.step_unclamped
# xylem:function step_unclamped_jl

function step_unclamped_jl(edge, x, width)
    if width <= 0
        return nothing
    end
    return (x - edge) / width + 0.5
end
