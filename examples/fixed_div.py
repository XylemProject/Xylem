Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_div(a, b):
    """Divide two Q16.16 values. Quotient truncates toward zero and saturates to int32. Divide by zero saturates by the sign of a (0 / 0 returns 0)."""
    if b == 0:
        if a > 0:
            return Q16_MAX
        if a < 0:
            return Q16_MIN
        return 0
    # Truncate toward zero (C integer division), not Python's floor division.
    q = (abs(a) << 16) // abs(b)
    if (a < 0) != (b < 0):
        q = -q
    return _sat(q)


def _sat(v):
    if v > Q16_MAX:
        return Q16_MAX
    if v < Q16_MIN:
        return Q16_MIN
    return v
