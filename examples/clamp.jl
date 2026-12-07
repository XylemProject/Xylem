# xylem:job xylem:util.clamp
# xylem:function clamp_jl

function clamp_jl(value, minimum, maximum)
    if value < minimum
        return minimum
    end
    if value > maximum
        return maximum
    end
    return value
end
