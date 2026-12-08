# xylem:job xylem:math.next_power_of_two
# xylem:function next_power_of_two_jl

function next_power_of_two_jl(n)
    p = 1
    while p < n
        p *= 2
    end
    return p
end
