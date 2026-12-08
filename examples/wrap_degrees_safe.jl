# xylem:job xylem:math.wrap_degrees_safe
# xylem:function wrap_degrees_safe_jl

function wrap_degrees_safe_jl(d)
    if !isfinite(d)
        return nothing
    end
    return mod(d + 180, 360) - 180
end
