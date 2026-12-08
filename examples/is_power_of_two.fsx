// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_fs

let is_power_of_two_fs (n: int) : bool =
    n > 0 && (n &&& (n - 1)) = 0
