Q16_MAX = 0x7FFFFFFF


def fixed_length2(x, y):
    """Length of a Q16.16 2D vector, floored to a Q16.16 step and saturated to int32. Uses the fixed_sqrt bit-by-bit root on the raw sum of squares."""
    # sqrt((x/65536)^2 + (y/65536)^2) * 65536 == sqrt(x*x + y*y), so the
    # integer root of the raw Q32.32 sum is already the Q16.16 length. This is
    # fixed_sqrt's root taken one step earlier: no precision is lost squaring
    # small components, and nothing overflows for large ones. The sum fits an
    # unsigned 64-bit int in C.
    return min(_isqrt(x * x + y * y), Q16_MAX)


def _isqrt(n):
    # Same digit-by-digit root as fixed_sqrt: floor(sqrt(n)), no division.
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
