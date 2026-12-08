# xylem:job xylem:math.max3
# xylem:function max3_jl

function max3_jl(x, y, z)
    m = x >= y ? x : y
    return m >= z ? m : z
end
