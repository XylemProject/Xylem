# xylem:job xylem:math.noise1_safe
# xylem:function noise1_safe_jl

function noise1_safe_jl(x)
    if !isfinite(x)
        return nothing
    end
    i = floor(Int, x)
    f = x - i
    a = ((i * 1103515245 + 12345) & 2147483647) / 2147483647
    b = (((i + 1) * 1103515245 + 12345) & 2147483647) / 2147483647
    u = f * f * (3 - 2 * f)
    return a + (b - a) * u
end
