Q16_ONE = 0x10000


def fixed_saturate(value):
    """Clamp a Q16.16 value to the unit range [0, 1.0]. The same result as fixed_clamp(value, 0, 1.0), kept as a one-argument primitive for the common rendering case."""
    if value < 0:
        return 0
    if value > Q16_ONE:
        return Q16_ONE
    return value
