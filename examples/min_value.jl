# xylem:job xylem:math.min_value
# xylem:function min_value_jl

function min_value_jl(left, right)
    if left < right
        return left
    end
    return right
end
