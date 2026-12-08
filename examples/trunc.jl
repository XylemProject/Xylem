# xylem:job xylem:math.trunc
# xylem:function trunc_jl

function trunc_jl(x)
    if !isfinite(x)
        return nothing
    end
    if x >= 0
        return fld(x, 1)
    end
    return -fld(-x, 1)
end
