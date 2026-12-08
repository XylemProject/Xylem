// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_fs

let circle_circle_fs (c1x: float) (c1y: float) (r1: float) (c2x: float) (c2y: float) (r2: float) : bool =
    let dx = c2x - c1x
    let dy = c2y - c1y
    let reach = r1 + r2
    dx * dx + dy * dy <= reach * reach
