Q16_ONE = 0x10000
Q16_MAX = 0x7FFFFFFF


def fixed_ray_circle(ox, oy, dx, dy, cx, cy, r):
    """Q16.16 ray from (ox, oy) along (dx, dy) against the circle at (cx, cy) with radius r. Returns (1.0, t) on a hit, (0, 0) on a miss. t is the smallest t >= 0 where the ray touches the circle (0 if it starts inside or on it), in units of the direction vector (distance when the direction is unit length), truncated and saturated to int32. A zero direction never hits from outside."""
    # Closest-approach form of the ray_circle quadratic, with f = o - c:
    #   tc = -dot(f, d) / dot(d, d)       t at the point nearest the center
    #   p  = f + tc * d                   that point, relative to the center
    #   t  = tc - sqrt((r^2 - |p|^2) / dot(d, d))
    # The textbook disc = b^2 - a*c subtracts two terms that grow with the
    # squared distance, so 1 LSB of rounding in b moved near-grazing hits by
    # whole units at a distance of ~1000. Here every square is at most r^2.
    # All products are floored (>> 16) in int64, as in fixed_dot2.
    fx = ox - cx
    fy = oy - cy
    rr = (r * r) >> 16
    if ((fx * fx) >> 16) + ((fy * fy) >> 16) <= rr:
        return (Q16_ONE, 0)  # starts inside or on the circle
    a = ((dx * dx) >> 16) + ((dy * dy) >> 16)
    if a == 0:
        return (0, 0)
    b = ((fx * dx) >> 16) + ((fy * dy) >> 16)
    if b >= 0:
        return (0, 0)  # outside and not heading toward the center
    tc = ((-b) << 16) // a
    px = fx + ((tc * dx) >> 16)
    py = fy + ((tc * dy) >> 16)
    h = rr - ((px * px) >> 16) - ((py * py) >> 16)
    if h < 0:
        return (0, 0)  # closest approach is outside the circle
    t = tc - _isqrt(((h << 16) // a) << 16)
    if t < 0:
        t = 0  # origin is on the circle to within rounding
    return (Q16_ONE, Q16_MAX if t > Q16_MAX else t)


def _isqrt(n):
    # Same digit-by-digit root as fixed_sqrt: floor(sqrt(n)), no division.
    # Starts at the top even bit of n, so it is exact for any n >= 0.
    root = 0
    bit = 1 << ((n.bit_length() - 1) & ~1) if n > 0 else 0
    while bit != 0:
        if n >= root + bit:
            n -= root + bit
            root = (root >> 1) + bit
        else:
            root >>= 1
        bit >>= 2
    return root
