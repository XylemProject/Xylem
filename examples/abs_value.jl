# xylem:job xylem:math.abs_value
# xylem:function abs_value_jl

function abs_value_jl(value)
    if value < 0
        return -value
    end
    return value
end
