def fixed_clamp(value, lo, hi):
    """Clamp a Q16.16 value to the inclusive range [lo, hi]. If lo > hi, the lo test wins first, same as clamp."""
    if value < lo:
        return lo
    if value > hi:
        return hi
    return value
