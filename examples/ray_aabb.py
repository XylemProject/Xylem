import math


def ray_aabb(rx, ry, rdx, rdy, ax, ay, aw, ah):
    """Ray from (rx, ry) along (rdx, rdy) against the box with corner (ax, ay), width aw, height ah. Returns the smallest t >= 0 where the ray touches the box (0.0 if it starts inside), or -1.0 for no hit. t is in units of the direction vector."""
    t_min = 0.0
    t_max = math.inf
    if rdx == 0:
        if rx < ax or rx > ax + aw:
            return -1.0
    else:
        t1 = (ax - rx) / rdx
        t2 = (ax + aw - rx) / rdx
        if t1 > t2:
            t1, t2 = t2, t1
        t_min = max(t_min, t1)
        t_max = min(t_max, t2)
        if t_min > t_max:
            return -1.0
    if rdy == 0:
        if ry < ay or ry > ay + ah:
            return -1.0
    else:
        t1 = (ay - ry) / rdy
        t2 = (ay + ah - ry) / rdy
        if t1 > t2:
            t1, t2 = t2, t1
        t_min = max(t_min, t1)
        t_max = min(t_max, t2)
        if t_min > t_max:
            return -1.0
    return t_min
