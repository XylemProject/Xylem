Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_reflect_vector(vx, vy, nx, ny):
    """Reflect Q16.16 vector (vx, vy) off a surface with unit-length Q16.16 normal (nx, ny): v - 2 * dot(v, n) * n. Products are floored (shift right 16); the result is saturated to int32. The normal is assumed unit length and is not checked."""
    # d is fixed_dot2(v, n) without its final saturation: kept in int64, so a
    # long v against a diagonal normal (|d| up to ~46341.0) still reflects
    # correctly instead of being clipped at 32768.0. With |n| <= 1.0 every
    # intermediate fits int64 in C.
    d = ((vx * nx) >> 16) + ((vy * ny) >> 16)
    d2 = d * 2
    return (_sat(vx - ((d2 * nx) >> 16)), _sat(vy - ((d2 * ny) >> 16)))


def _sat(v):
    if v > Q16_MAX:
        return Q16_MAX
    if v < Q16_MIN:
        return Q16_MIN
    return v
