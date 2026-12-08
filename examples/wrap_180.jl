# xylem:job xylem:math.wrap_180
# xylem:function wrap_180_jl

function wrap_180_jl(d)
    r = mod(d, 360)
    if r > 180
        r -= 360
    end
    return r
end
