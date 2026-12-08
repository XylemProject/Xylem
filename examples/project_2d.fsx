// xylem:job xylem:math.project_2d
// xylem:function project_2d_fs

let project_2d_fs (vx: float) (vy: float) (ox: float) (oy: float) : float * float =
    let denom = ox * ox + oy * oy
    if denom = 0.0 then (0.0, 0.0)
    else
        let scale = (vx * ox + vy * oy) / denom
        (scale * ox, scale * oy)
