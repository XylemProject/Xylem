# xylem:job xylem:math.log_safe
# xylem:function log_safe_jl

function log_safe_jl(x)
    if !isfinite(x) || x <= 0
        return nothing
    end
    return log(x)
end
