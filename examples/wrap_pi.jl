# xylem:job xylem:math.wrap_pi
# xylem:function wrap_pi_jl

function wrap_pi_jl(a)
    r = mod(a, 2 * pi)
    if r > pi
        r -= 2 * pi
    end
    return r
end
