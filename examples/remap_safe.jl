# xylem:job xylem:math.remap_safe
# xylem:function remap_safe_jl

function remap_safe_jl(x, in_min, in_max, out_min, out_max)
    if !(isfinite(x) && isfinite(in_min) && isfinite(in_max) && isfinite(out_min) && isfinite(out_max))
        return nothing
    end
    if in_min == in_max
        return nothing
    end
    return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
end
