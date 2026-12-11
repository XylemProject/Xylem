Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_map_range(value, in_min, in_max, out_min, out_max):
    """Map Q16.16 value from [in_min, in_max] onto [out_min, out_max] by linear interpolation, without clamping (values outside the input range extrapolate). out_min + (value - in_min) * (out_max - out_min) / (in_max - in_min), with one rounding: the quotient truncates toward zero. A zero-width input range returns out_min, same as map_range. Saturated to int32."""
    if in_max == in_min:
        return out_min
    # One multiply-divide instead of map_range's t-then-lerp: t rounded to
    # Q16.16 first would be off by up to |out span| * 2^-16 (0.15 at a span
    # of 30000). Each factor is < 2^32. In C, use magnitudes in uint64:
    # q = (n / d) * s + ((n % d) * s) / d, where (n % d) * s < 2^64, and
    # saturate if (n / d) * s overflows.
    n = value - in_min
    s = out_max - out_min
    d = in_max - in_min
    q = (abs(n) * abs(s)) // abs(d)
    if (n < 0) ^ (s < 0) ^ (d < 0):
        q = -q
    return _sat(out_min + q)


def _sat(v):
    if v > Q16_MAX:
        return Q16_MAX
    if v < Q16_MIN:
        return Q16_MIN
    return v
