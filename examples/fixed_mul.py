Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_mul(a, b):
    """Multiply two Q16.16 values. Product is floored (arithmetic shift right 16) and saturated to int32."""
    # Full 64-bit product, then >> 16. Python >> floors, same as an arithmetic
    # shift on a signed int64 in C.
    return _sat((a * b) >> 16)


def _sat(v):
    if v > Q16_MAX:
        return Q16_MAX
    if v < Q16_MIN:
        return Q16_MIN
    return v
