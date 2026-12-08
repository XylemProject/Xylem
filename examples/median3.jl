# xylem:job xylem:math.median3
# xylem:function median3_jl

function median3_jl(x, y, z)
    if x > y
        x, y = y, x
    end
    if y > z
        y, z = z, y
    end
    if x > y
        x, y = y, x
    end
    return y
end
