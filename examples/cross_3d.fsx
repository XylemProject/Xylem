// xylem:job xylem:math.cross_3d
// xylem:function cross_3d_fs

let cross_3d_fs (x1: float) (y1: float) (z1: float) (x2: float) (y2: float) (z2: float) : float * float * float =
    (y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2)
