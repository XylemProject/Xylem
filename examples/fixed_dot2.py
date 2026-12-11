Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_dot2(ax, ay, bx, by):
    """2D dot product of two Q16.16 vectors: ax*bx + ay*by, as Q16.16 saturated to int32. Each product is floored (shift right 16) before the add."""
    # Shifting each product first keeps every intermediate inside int64 in C;
    # summing two raw 62-bit products could overflow it.
    return _sat(((ax * bx) >> 16) + ((ay * by) >> 16))


def _sat(v):
    if v > Q16_MAX:
        return Q16_MAX
    if v < Q16_MIN:
        return Q16_MIN
    return v
