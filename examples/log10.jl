# xylem:job xylem:math.log10
# xylem:function log10_jl

function log10_jl(x)
    if x <= 0
        return nothing
    end
    return log10(x)
end
