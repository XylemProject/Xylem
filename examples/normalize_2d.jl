# xylem:job xylem:math.normalize_2d
# xylem:function normalize_2d_jl

function normalize_2d_jl(x, y)
    len = sqrt(x * x + y * y)
    if len == 0
        return (0.0, 0.0)
    end
    return (x / len, y / len)
end
