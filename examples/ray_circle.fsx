// xylem:job xylem:physics.ray_circle
// xylem:function ray_circle_fs

let ray_circle_fs (rx: float) (ry: float) (rdx: float) (rdy: float) (cx: float) (cy: float) (cr: float) : float =
    let fx = rx - cx
    let fy = ry - cy
    let c = fx * fx + fy * fy - cr * cr
    if c <= 0.0 then 0.0
    else
        let a = rdx * rdx + rdy * rdy
        if a = 0.0 then -1.0
        else
            let b = fx * rdx + fy * rdy
            let disc = b * b - a * c
            if disc < 0.0 then -1.0
            else
                let t = (-b - sqrt disc) / a
                if t < 0.0 then -1.0 else t
