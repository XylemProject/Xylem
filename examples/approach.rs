// xylem:job xylem:math.approach
// xylem:function approach_rs

// f64 so float inputs match the Python reference; integer inputs still come back exact (|x| < 2**53).
#[no_mangle]
pub extern "C" fn approach_rs(current: f64, target: f64, mut step: f64) -> f64 {
    if step < 0.0 {
        step = -step;
    }
    if current < target {
        let next_value = current + step;
        if next_value > target {
            return target;
        }
        return next_value;
    }
    let next_value = current - step;
    if next_value < target {
        return target;
    }
    next_value
}
