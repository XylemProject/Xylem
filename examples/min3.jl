# xylem:job xylem:math.min3
# xylem:function min3_jl

function min3_jl(x, y, z)
    m = x <= y ? x : y
    return m <= z ? m : z
end
