# xylem:job xylem:math.max_value
# xylem:function max_value_jl

function max_value_jl(left, right)
    if left > right
        return left
    end
    return right
end
