# xylem:job xylem:math.lerp_safe
# xylem:function lerp_safe_jl

function lerp_safe_jl(start, stop, t)
    if !(isfinite(start) && isfinite(stop) && isfinite(t))
        return nothing
    end
    return start + (stop - start) * t
end
