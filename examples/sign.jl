# xylem:job xylem:math.sign
# xylem:function sign_jl

function sign_jl(value)
    if value < 0
        return -1
    end
    if value > 0
        return 1
    end
    return 0
end
