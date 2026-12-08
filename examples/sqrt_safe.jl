# xylem:job xylem:math.sqrt_safe
# xylem:function sqrt_safe_jl

function sqrt_safe_jl(x)
    if x < 0
        return nothing
    end
    return sqrt(x)
end
