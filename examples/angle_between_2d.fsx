// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_fs

let angle_between_2d_fs (x1: float) (y1: float) (x2: float) (y2: float) : float =
    atan2 (abs (x1 * y2 - y1 * x2)) (x1 * x2 + y1 * y2)
