# xylem:job xylem:math.remap_unclamped
# xylem:function remap_unclamped_jl

function remap_unclamped_jl(x, in_min, in_max, out_min, out_max)
    if in_min == in_max
        return nothing
    end
    return out_min + (out_max - out_min) * (x - in_min) / (in_max - in_min)
end
