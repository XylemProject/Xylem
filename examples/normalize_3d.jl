# xylem:job xylem:math.normalize_3d
# xylem:function normalize_3d_jl

function normalize_3d_jl(x, y, z)
    len = sqrt(x * x + y * y + z * z)
    if len == 0
        return (0.0, 0.0, 0.0)
    end
    return (x / len, y / len, z / len)
end
