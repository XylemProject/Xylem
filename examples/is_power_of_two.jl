# xylem:job xylem:math.is_power_of_two
# xylem:function is_power_of_two_jl

function is_power_of_two_jl(n)
    return n > 0 && (n & (n - 1)) == 0
end
