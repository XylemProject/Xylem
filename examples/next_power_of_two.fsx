// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_fs

let next_power_of_two_fs (n: int) : int =
    let mutable p = 1
    while p < n do
        p <- p * 2
    p
