Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_cross2(ax, ay, bx, by):
    """2D cross product (z of the 3D cross) of two Q16.16 vectors: ax*by - ay*bx, as Q16.16 saturated to int32. Each product is floored (shift right 16) before the subtract."""
    return _sat(((ax * by) >> 16) - ((ay * bx) >> 16))


def _sat(v):
    if v > Q16_MAX:
        return Q16_MAX
    if v < Q16_MIN:
        return Q16_MIN
    return v
