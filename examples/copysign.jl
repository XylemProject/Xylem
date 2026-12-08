# xylem:job xylem:math.copysign
# xylem:function copysign_jl

function copysign_jl(x, y)
    if !(isfinite(x) && isfinite(y))
        return nothing
    end
    if y < 0
        return -abs(x)
    end
    return abs(x)
end
