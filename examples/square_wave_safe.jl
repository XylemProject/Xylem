# xylem:job xylem:math.square_wave_safe
# xylem:function square_wave_safe_jl

function square_wave_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    return mod(x, 2) < 1 ? 1 : 0
end
