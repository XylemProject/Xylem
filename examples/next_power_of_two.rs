// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_rs

#[no_mangle]
pub extern "C" fn next_power_of_two_rs(n: i32) -> i32 {
    let mut p: i32 = 1;
    while p < n {
        p *= 2;
    }
    p
}
