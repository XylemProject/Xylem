# xylem:job xylem:math.bias_safe
# xylem:function bias_safe_jl

function bias_safe_jl(x, b)
    if !(isfinite(x) && isfinite(b))
        return nothing
    end
    return x^(log(b) / log(0.5))
end
