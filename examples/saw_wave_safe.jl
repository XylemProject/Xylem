# xylem:job xylem:math.saw_wave_safe
# xylem:function saw_wave_safe_jl

function saw_wave_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    return x - floor(Int, x)
end
