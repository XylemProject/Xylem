// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_rs

#[repr(C)]
pub struct Spring {
    pub current: f64,
    pub velocity: f64,
}

#[no_mangle]
pub extern "C" fn spring_damper_rs(current: f64, target: f64, velocity: f64, k: f64, damping: f64, dt: f64) -> Spring {
    let accel = k * (target - current) - damping * velocity;
    let new_velocity = velocity + accel * dt;
    let new_current = current + new_velocity * dt;
    Spring { current: new_current, velocity: new_velocity }
}
