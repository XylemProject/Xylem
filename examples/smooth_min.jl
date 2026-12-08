# xylem:job xylem:math.smooth_min
# xylem:function smooth_min_jl

function smooth_min_jl(a, b, k)
    if k <= 0
        return min(a, b)
    end
    h = max(k - abs(a - b), 0) / k
    return min(a, b) - h * h * k * 0.25
end
