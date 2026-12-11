def fixed_normalize2(x, y):
    """Unit vector in the direction of Q16.16 (x, y), as a Q16.16 tuple. Components truncate toward zero. The zero vector returns (0, 0), same as normalize_2d."""
    if x == 0 and y == 0:
        return (0, 0)
    # Direction does not change when both parts are scaled by the same power
    # of two, so shift tiny vectors up first. Without this, (1, 1) would have
    # length 1 LSB and "normalize" to (1.0, 1.0).
    while -0x40000000 < x < 0x40000000 and -0x40000000 < y < 0x40000000:
        x <<= 1
        y <<= 1
    length = _isqrt(x * x + y * y)
    return (_div_trunc(x << 16, length), _div_trunc(y << 16, length))


def _div_trunc(n, d):
    # C-style integer division: truncate toward zero. d is always > 0 here.
    q = abs(n) // d
    return -q if n < 0 else q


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
