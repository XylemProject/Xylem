# xylem:job xylem:math.smooth_max
# xylem:function smooth_max_jl

function smooth_max_jl(a, b, k)
    if k <= 0
        return max(a, b)
    end
    h = max(k - abs(a - b), 0) / k
    return max(a, b) + h * h * k * 0.25
end
