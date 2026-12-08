# xylem:job xylem:math.saturate_safe
# xylem:function saturate_safe_jl

function saturate_safe_jl(value)
    if !isfinite(value)
        return nothing
    end
    if value < 0
        return 0
    end
    if value > 1
        return 1
    end
    return value
end
