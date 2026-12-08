# xylem:job xylem:physics.ray_aabb
# xylem:function ray_aabb_jl

function ray_aabb_jl(rx, ry, rdx, rdy, ax, ay, aw, ah)
    t_min = 0.0
    t_max = Inf
    if rdx == 0
        if rx < ax || rx > ax + aw
            return -1.0
        end
    else
        t1 = (ax - rx) / rdx
        t2 = (ax + aw - rx) / rdx
        if t1 > t2
            t1, t2 = t2, t1
        end
        if t1 > t_min
            t_min = t1
        end
        if t2 < t_max
            t_max = t2
        end
        if t_min > t_max
            return -1.0
        end
    end
    if rdy == 0
        if ry < ay || ry > ay + ah
            return -1.0
        end
    else
        t1 = (ay - ry) / rdy
        t2 = (ay + ah - ry) / rdy
        if t1 > t2
            t1, t2 = t2, t1
        end
        if t1 > t_min
            t_min = t1
        end
        if t2 < t_max
            t_max = t2
        end
        if t_min > t_max
            return -1.0
        end
    end
    return t_min
end
