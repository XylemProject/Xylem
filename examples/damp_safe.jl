# xylem:job xylem:math.damp_safe
# xylem:function damp_safe_jl

function damp_safe_jl(current, target, rate, dt)
    if !(isfinite(current) && isfinite(target) && isfinite(rate) && isfinite(dt))
        return nothing
    end
    if dt <= 0
        return nothing
    end
    return current + (target - current) * (1 - exp(-rate * dt))
end
