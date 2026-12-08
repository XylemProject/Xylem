# xylem:job xylem:math.mix_safe
# xylem:function mix_safe_jl

function mix_safe_jl(a, b, t)
    if !(isfinite(a) && isfinite(b) && isfinite(t))
        return nothing
    end
    return a + (b - a) * t
end
