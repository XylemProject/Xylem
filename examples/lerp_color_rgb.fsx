// xylem:job xylem:render.lerp_color_rgb
// xylem:function lerp_color_rgb_fs

let lerp_color_rgb_fs (r1: float) (g1: float) (b1: float) (r2: float) (g2: float) (b2: float) (t: float) : float * float * float =
    (r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t)
