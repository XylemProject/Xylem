// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_fs

let look_direction_2d_fs (from_x: float) (from_y: float) (to_x: float) (to_y: float) : float =
    atan2 (to_y - from_y) (to_x - from_x)
