// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_fs

let point_in_circle_fs (px: float) (py: float) (cx: float) (cy: float) (cr: float) : bool =
    let dx = px - cx
    let dy = py - cy
    dx * dx + dy * dy <= cr * cr
