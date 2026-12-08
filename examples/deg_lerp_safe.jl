# xylem:job xylem:math.deg_lerp_safe
# xylem:function deg_lerp_safe_jl

function deg_lerp_safe_jl(a, b, t)
    if !(isfinite(a) && isfinite(b) && isfinite(t))
        return nothing
    end
    d = mod(b - a + 180, 360) - 180
    return a + d * t
end
