// xylem:job xylem:math.project_3d
// xylem:function project_3d_fs

let project_3d_fs (vx: float) (vy: float) (vz: float) (ox: float) (oy: float) (oz: float) : float * float * float =
    let denom = ox * ox + oy * oy + oz * oz
    if denom = 0.0 then (0.0, 0.0, 0.0)
    else
        let scale = (vx * ox + vy * oy + vz * oz) / denom
        (scale * ox, scale * oy, scale * oz)
