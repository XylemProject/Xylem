// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_kt

fun next_power_of_two_kt(n: Long): Long {
    var p = 1L
    while (p < n) {
        p *= 2L
    }
    return p
}
