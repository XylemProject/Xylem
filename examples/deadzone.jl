# xylem:job xylem:math.deadzone
# xylem:function deadzone_jl

function deadzone_jl(value, threshold)
    if threshold < 0
        threshold = -threshold
    end
    if value < 0
        if -value <= threshold
            return 0
        end
        return value
    end
    if value <= threshold
        return 0
    end
    return value
end
