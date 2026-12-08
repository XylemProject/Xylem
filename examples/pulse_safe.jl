# xylem:job xylem:math.pulse_safe
# xylem:function pulse_safe_jl

function pulse_safe_jl(x, duty)
    if !(isfinite(x) && isfinite(duty))
        return nothing
    end
    if duty <= 0 || duty >= 1
        return nothing
    end
    return mod(x, 1) < duty ? 1 : 0
end
