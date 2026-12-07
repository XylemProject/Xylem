// xylem:job xylem:util.clamp
// xylem:function clamp_fs

let clamp_fs (value: int) (minimum: int) (maximum: int) : int =
    if value < minimum then minimum
    elif value > maximum then maximum
    else value
