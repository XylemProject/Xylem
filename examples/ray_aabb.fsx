// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_fs

let ray_aabb_fs (rx: float) (ry: float) (rdx: float) (rdy: float) (ax: float) (ay: float) (aw: float) (ah: float) : float =
    let mutable tMin = 0.0
    let mutable tMax = infinity
    let mutable hit = true
    if rdx = 0.0 then
        if rx < ax || rx > ax + aw then hit <- false
    else
        let mutable t1 = (ax - rx) / rdx
        let mutable t2 = (ax + aw - rx) / rdx
        if t1 > t2 then
            let tmp = t1
            t1 <- t2
            t2 <- tmp
        tMin <- max tMin t1
        tMax <- min tMax t2
        if tMin > tMax then hit <- false
    if hit then
        if rdy = 0.0 then
            if ry < ay || ry > ay + ah then hit <- false
        else
            let mutable t1 = (ay - ry) / rdy
            let mutable t2 = (ay + ah - ry) / rdy
            if t1 > t2 then
                let tmp = t1
                t1 <- t2
                t2 <- tmp
            tMin <- max tMin t1
            tMax <- min tMax t2
            if tMin > tMax then hit <- false
    if hit then tMin else -1.0
