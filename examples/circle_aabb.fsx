// xylem:job xylem:physics.circle_aabb
// xylem:function circle_aabb_fs

let circle_aabb_fs (cx: float) (cy: float) (cr: float) (ax: float) (ay: float) (aw: float) (ah: float) : bool =
    let nearestX = min (max cx ax) (ax + aw)
    let nearestY = min (max cy ay) (ay + ah)
    let dx = cx - nearestX
    let dy = cy - nearestY
    dx * dx + dy * dy <= cr * cr
