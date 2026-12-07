// xylem:job xylem:math.smoothstep
// xylem:function smoothstep_fs

let smoothstep_fs (edge0: float) (edge1: float) (x: float) : float =
    let t = (x - edge0) / (edge1 - edge0)
    let t = if t < 0.0 then 0.0 else t
    let t = if t > 1.0 then 1.0 else t
    t * t * (3.0 - 2.0 * t)
