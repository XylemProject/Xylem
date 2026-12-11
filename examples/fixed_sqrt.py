def fixed_sqrt(x):
    """Square root of a Q16.16 value, floored to the nearest Q16.16 step below. Bit-by-bit integer root (no division). Negative input returns 0."""
    if x <= 0:
        return 0
    # sqrt(x / 65536) * 65536 == sqrt(x * 65536), so take the integer root of x << 16.
    return _isqrt(x << 16)


def _isqrt(n):
    # Digit-by-digit binary square root: shifts, adds and compares only, so it
    # ports to cores with no hardware divider. Returns floor(sqrt(n)).
    root = 0
    bit = 1 << 62
    while bit > n:
        bit >>= 2
    while bit != 0:
        if n >= root + bit:
            n -= root + bit
            root = (root >> 1) + bit
        else:
            root >>= 1
        bit >>= 2
    return root
