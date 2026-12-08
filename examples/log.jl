# xylem:job xylem:math.log
# xylem:function log_jl

function log_jl(x)
    if x <= 0
        return nothing
    end
    return log(x)
end
