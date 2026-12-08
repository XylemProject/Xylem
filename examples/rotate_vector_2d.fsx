// xylem:job xylem:math.rotate_vector_2d
// xylem:function rotate_vector_2d_fs

let rotate_vector_2d_fs (vx: float) (vy: float) (angle_radians: float) : float * float =
    let c = cos angle_radians
    let s = sin angle_radians
    (vx * c - vy * s, vx * s + vy * c)
