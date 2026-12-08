# xylem:job xylem:math.approach
# xylem:function approach_jl

function approach_jl(current, target, step)
    if step < 0
        step = -step
    end
    if current < target
        next_value = current + step
        if next_value > target
            return target
        end
        return next_value
    end
    next_value = current - step
    if next_value < target
        return target
    end
    return next_value
end
