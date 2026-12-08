# xylem:job xylem:math.wrap_value
# xylem:function wrap_value_jl

function wrap_value_jl(value, low, high)
    span = high - low
    if span == 0
        return low
    end
    offset = value - low
    return low + mod(offset, span)
end
