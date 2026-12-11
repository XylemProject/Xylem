Q16_ONE = 0x10000
Q16_MAX = 0x7FFFFFFF


def fixed_ray_aabb(ox, oy, dx, dy, min_x, min_y, max_x, max_y):
    """Q16.16 ray from (ox, oy) along (dx, dy) against the box [min_x, max_x] x [min_y, max_y] (edges inclusive). Slab method. Returns (1.0, t_near) on a hit, (0, 0) on a miss. t_near is the smallest t >= 0 where the ray touches the box (0 if it starts inside), in units of the direction vector, truncated and saturated to int32. Any direction length works."""
    # Slab method, same structure as ray_aabb: keep the running interval
    # [t_min, t_max] that lies inside every slab, starting from [0, inf).
    # Each t is held as an exact fraction num / den with den > 0, and slabs
    # are compared by cross-multiplying, so grazing and corner hits are
    # decided exactly. |num| < 2^32 and den <= 2^31, so every product fits
    # int64 in C. Only the final t is rounded.
    min_num, min_den = 0, 1
    max_num, max_den = 1, 0  # den 0 stands for +infinity
    for o, d, lo, hi in ((ox, dx, min_x, max_x), (oy, dy, min_y, max_y)):
        if d == 0:
            # Parallel to this slab: either always inside it or never.
            if o < lo or o > hi:
                return (0, 0)
            continue
        if d > 0:
            n1, n2, den = lo - o, hi - o, d
        else:
            n1, n2, den = o - lo, o - hi, -d
        if n1 > n2:
            n1, n2 = n2, n1
        # t_min = max(t_min, n1 / den)
        if n1 * min_den > min_num * den:
            min_num, min_den = n1, den
        # t_max = min(t_max, n2 / den)
        if max_den == 0 or n2 * max_den < max_num * den:
            max_num, max_den = n2, den
        if max_den != 0 and min_num * max_den > max_num * min_den:
            return (0, 0)
    t = (min_num << 16) // min_den  # min_num >= 0, so this truncates
    return (Q16_ONE, Q16_MAX if t > Q16_MAX else t)
