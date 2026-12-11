Q16_MAX = 0x7FFFFFFF


def fixed_abs(value):
    """Absolute value of a Q16.16 number. The one value with no int32 positive, -32768.0, saturates to the largest Q16.16 value."""
    if value < 0:
        value = -value
        if value > Q16_MAX:
            return Q16_MAX
    return value
