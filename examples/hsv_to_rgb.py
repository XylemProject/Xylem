import math


def hsv_to_rgb(h, s, v):
    """Convert HSV to RGB. All values are floats in 0..1; h wraps (h mod 1). Returns (r, g, b)."""
    if s == 0:
        return (v, v, v)
    h = (h % 1.0) * 6.0
    i = math.floor(h)
    f = h - i
    p = v * (1.0 - s)
    q = v * (1.0 - s * f)
    t = v * (1.0 - s * (1.0 - f))
    if i == 0:
        return (v, t, p)
    if i == 1:
        return (q, v, p)
    if i == 2:
        return (p, v, t)
    if i == 3:
        return (p, q, v)
    if i == 4:
        return (t, p, v)
    return (v, p, q)
