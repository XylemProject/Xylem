# xylem:job xylem:math.fmod
# xylem:function fmod_jl

function fmod_jl(x, y)
    if !(isfinite(x) && isfinite(y)) || y == 0
        return nothing
    end
    return rem(float(x), float(y))
end
