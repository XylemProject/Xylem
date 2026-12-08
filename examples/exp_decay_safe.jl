# xylem:job xylem:math.exp_decay_safe
# xylem:function exp_decay_safe_jl

function exp_decay_safe_jl(value, rate, t)
    if !(isfinite(value) && isfinite(rate) && isfinite(t))
        return nothing
    end
    if t < 0
        return nothing
    end
    return value * exp(-rate * t)
end
