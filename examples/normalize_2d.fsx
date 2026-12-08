// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_fs

let normalize_2d_fs (x: float) (y: float) : float * float =
    let length = sqrt (x * x + y * y)
    if length = 0.0 then (0.0, 0.0)
    else (x / length, y / length)
