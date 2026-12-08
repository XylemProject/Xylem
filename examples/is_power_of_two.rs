// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_rs

#[no_mangle]
pub extern "C" fn is_power_of_two_rs(n: i32) -> bool {
    n > 0 && (n & (n - 1)) == 0
}
