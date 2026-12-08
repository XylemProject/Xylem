# xylem:job xylem:math.expm1
# xylem:function expm1_jl

function expm1_jl(x)
    if !isfinite(x)
        return nothing
    end
    return expm1(float(x))
end
