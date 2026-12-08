// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_fs

let normalize_3d_fs (x: float) (y: float) (z: float) : float * float * float =
    let length = sqrt (x * x + y * y + z * z)
    if length = 0.0 then (0.0, 0.0, 0.0)
    else (x / length, y / length, z / length)
