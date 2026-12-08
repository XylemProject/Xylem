// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_fs

// Python float floor-mod (a % b): .NET % is fmod, then shift into b's sign.
let private pyMod (a: float) (b: float) : float =
    let m = a % b
    if m <> 0.0 then (if (b < 0.0) <> (m < 0.0) then m + b else m)
    elif b < 0.0 then -0.0
    else 0.0

let hsv_to_rgb_fs (h: float) (s: float) (v: float) : float * float * float =
    if s = 0.0 then (v, v, v)
    else
        let h = (pyMod h 1.0) * 6.0
        let i = floor h
        let f = h - i
        let p = v * (1.0 - s)
        let q = v * (1.0 - s * f)
        let t = v * (1.0 - s * (1.0 - f))
        if i = 0.0 then (v, t, p)
        elif i = 1.0 then (q, v, p)
        elif i = 2.0 then (p, v, t)
        elif i = 3.0 then (p, q, v)
        elif i = 4.0 then (t, p, v)
        else (v, p, q)
