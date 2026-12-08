// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_fs

let angle_between_3d_fs (x1: float) (y1: float) (z1: float) (x2: float) (y2: float) (z2: float) : float =
    let cx = y1 * z2 - z1 * y2
    let cy = z1 * x2 - x1 * z2
    let cz = x1 * y2 - y1 * x2
    atan2 (sqrt (cx * cx + cy * cy + cz * cz)) (x1 * x2 + y1 * y2 + z1 * z2)
