// xylem:job xylem:physics.point_in_aabb
// xylem:function point_in_aabb_fs

let point_in_aabb_fs (px: float) (py: float) (ax: float) (ay: float) (aw: float) (ah: float) : bool =
    ax <= px && px <= ax + aw && ay <= py && py <= ay + ah
