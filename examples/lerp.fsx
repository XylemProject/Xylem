// xylem:job xylem:math.lerp
// xylem:function lerp_fs

let lerp_fs (start: float) (finish: float) (t: float) : float =
    start + (finish - start) * t
