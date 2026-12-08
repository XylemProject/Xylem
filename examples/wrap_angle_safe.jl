# xylem:job xylem:math.wrap_angle_safe
# xylem:function wrap_angle_safe_jl

function wrap_angle_safe_jl(a)
    if !isfinite(a)
        return nothing
    end
    return mod(a + pi, 2 * pi) - pi
end
