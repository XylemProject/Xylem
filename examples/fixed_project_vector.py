Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_project_vector(ax, ay, bx, by):
    """Project Q16.16 vector (ax, ay) onto Q16.16 vector (bx, by): dot(a, b) / dot(b, b) * b. Returns a Q16.16 tuple, floored and saturated to int32. A zero-length b returns (0, 0), same as fixed_normalize2 and project_2d."""
    if bx == 0 and by == 0:
        return (0, 0)
    # The projection does not change when b is scaled, so if b's larger
    # component is 2^20 (16.0) or more, scale b down by a power of two until
    # it is below 2^20. Magnitudes are shifted (truncated toward zero), so b
    # and -b give the same result. This drops low bits of b only when b is
    # longer than 16.0, which leaves at least 20 bits of direction.
    sx, mx = (-1 if bx < 0 else 1), abs(bx)
    sy, my = (-1 if by < 0 else 1), abs(by)
    while mx >= 0x100000 or my >= 0x100000:
        mx >>= 1
        my >>= 1
    bx, by = sx * mx, sy * my
    # Exact floor(dot(a, b) * b / dot(b, b)). In C: ab < 2^53 and bb < 2^41 fit
    # int64, but ab * bx can need 73 bits, so use floor-div q = ab / bb with
    # remainder r (0 <= r < bb): result = q * bx + floor(r * bx / bb), where
    # r * bx < 2^61.
    ab = ax * bx + ay * by
    bb = bx * bx + by * by
    return (_sat((ab * bx) // bb), _sat((ab * by) // bb))


def _sat(v):
    if v > Q16_MAX:
        return Q16_MAX
    if v < Q16_MIN:
        return Q16_MIN
    return v
