# xylem:job xylem:math.approx_equal
# xylem:function approx_equal_jl

function approx_equal_jl(x, y, eps)
    if !(isfinite(x) && isfinite(y) && isfinite(eps)) || eps < 0
        return nothing
    end
    return abs(x - y) <= eps
end
