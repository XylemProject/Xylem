# pi in Q16.16: round(pi * 65536). One turn is exactly 2 * PI_Q16 so the
# range is a clean [-PI_Q16, PI_Q16).
PI_Q16 = 205887
TWO_PI_Q16 = 2 * PI_Q16


def fixed_wrap_angle(theta):
    """Wrap a Q16.16 angle in radians to [-pi, pi), with pi = 205887. Same convention as wrap_angle."""
    # Floor modulo first (never negative), then fold the top half down. No
    # theta + pi step, so nothing can overflow int32.
    r = theta % TWO_PI_Q16
    if r >= PI_Q16:
        r -= TWO_PI_Q16
    return r
