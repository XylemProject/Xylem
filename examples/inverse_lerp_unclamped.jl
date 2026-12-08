# xylem:job xylem:math.inverse_lerp_unclamped
# xylem:function inverse_lerp_unclamped_jl

function inverse_lerp_unclamped_jl(a, b, x)
    if a == b
        return nothing
    end
    return (x - a) / (b - a)
end
