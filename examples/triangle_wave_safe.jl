# xylem:job xylem:math.triangle_wave_safe
# xylem:function triangle_wave_safe_jl

function triangle_wave_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    return 1 - abs(2 * mod(x, 1) - 1)
end
