// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_fs

// Python float floor-mod (a % b): .NET % is fmod, then shift into b's sign.
let private pyMod (a: float) (b: float) : float =
    let m = a % b
    if m <> 0.0 then (if (b < 0.0) <> (m < 0.0) then m + b else m)
    elif b < 0.0 then -0.0
    else 0.0

let rgb_to_hsv_fs (r: float) (g: float) (b: float) : float * float * float =
    let high = max (max r g) b
    let low = min (min r g) b
    if high = low then (0.0, 0.0, high)
    else
        let d = high - low
        let s = d / high
        let h =
            if high = r then pyMod ((g - b) / d) 6.0
            elif high = g then (b - r) / d + 2.0
            else (r - g) / d + 4.0
        (h / 6.0, s, high)
