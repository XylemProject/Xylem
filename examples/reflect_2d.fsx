// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_fs

let reflect_2d_fs (vx: float) (vy: float) (nx: float) (ny: float) : float * float =
    let d = vx * nx + vy * ny
    (vx - 2.0 * d * nx, vy - 2.0 * d * ny)
