# xylem:job xylem:math.clamp_angle
# xylem:function clamp_angle_jl

function clamp_angle_jl(a, lo, hi)
    span = mod(hi - lo, 360)
    off = mod(a - lo, 360)
    if off <= span
        return mod(lo + off, 360)
    end
    if off - span <= 360 - off
        return mod(hi, 360)
    end
    return mod(lo, 360)
end
