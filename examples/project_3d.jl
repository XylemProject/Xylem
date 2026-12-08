# xylem:job xylem:math.project_3d
# xylem:function project_3d_jl

function project_3d_jl(vx, vy, vz, ox, oy, oz)
    denom = ox * ox + oy * oy + oz * oz
    if denom == 0
        return (0.0, 0.0, 0.0)
    end
    scale = (vx * ox + vy * oy + vz * oz) / denom
    return (scale * ox, scale * oy, scale * oz)
end
