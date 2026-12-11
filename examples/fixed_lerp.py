Q16_ONE = 0x10000


def fixed_lerp(a, b, t):
    """Linear interpolate from Q16.16 a to b by Q16.16 t. t is clamped to [0, 1.0]; the step is floored (shift right 16). t = 0 gives a, t = 1.0 gives b."""
    # Clamping t keeps (b - a) * t inside 49 bits, so an int64 product is safe,
    # and keeps the result between a and b, so it always fits int32.
    if t < 0:
        t = 0
    elif t > Q16_ONE:
        t = Q16_ONE
    return a + (((b - a) * t) >> 16)
