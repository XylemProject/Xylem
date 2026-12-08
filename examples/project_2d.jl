# xylem:job xylem:math.project_2d
# xylem:function project_2d_jl

function project_2d_jl(vx, vy, ox, oy)
    denom = ox * ox + oy * oy
    if denom == 0
        return (0.0, 0.0)
    end
    scale = (vx * ox + vy * oy) / denom
    return (scale * ox, scale * oy)
end
