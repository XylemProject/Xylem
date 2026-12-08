# xylem:job xylem:math.sinc
# xylem:function sinc_jl

function sinc_jl(x)
    if !isfinite(x)
        return nothing
    end
    if x == 0
        return 1.0
    end
    return sin(x) / x
end
