# xylem:job xylem:math.remainder
# xylem:function remainder_jl

function remainder_jl(x, y)
    if !(isfinite(x) && isfinite(y)) || y == 0
        return nothing
    end
    return rem(float(x), float(y), RoundNearest)
end
