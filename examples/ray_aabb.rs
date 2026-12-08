// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_rs

#[no_mangle]
pub extern "C" fn ray_aabb_rs(rx: f64, ry: f64, rdx: f64, rdy: f64, ax: f64, ay: f64, aw: f64, ah: f64) -> f64 {
    let mut t_min: f64 = 0.0;
    let mut t_max: f64 = f64::INFINITY;
    if rdx == 0.0 {
        if rx < ax || rx > ax + aw {
            return -1.0;
        }
    } else {
        let mut t1 = (ax - rx) / rdx;
        let mut t2 = (ax + aw - rx) / rdx;
        if t1 > t2 {
            std::mem::swap(&mut t1, &mut t2);
        }
        if t1 > t_min {
            t_min = t1;
        }
        if t2 < t_max {
            t_max = t2;
        }
        if t_min > t_max {
            return -1.0;
        }
    }
    if rdy == 0.0 {
        if ry < ay || ry > ay + ah {
            return -1.0;
        }
    } else {
        let mut t1 = (ay - ry) / rdy;
        let mut t2 = (ay + ah - ry) / rdy;
        if t1 > t2 {
            std::mem::swap(&mut t1, &mut t2);
        }
        if t1 > t_min {
            t_min = t1;
        }
        if t2 < t_max {
            t_max = t2;
        }
        if t_min > t_max {
            return -1.0;
        }
    }
    t_min
}
