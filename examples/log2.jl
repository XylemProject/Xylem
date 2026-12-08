# xylem:job xylem:math.log2
# xylem:function log2_jl

function log2_jl(x)
    if x <= 0
        return nothing
    end
    return log2(x)
end
