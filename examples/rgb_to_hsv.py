def rgb_to_hsv(r, g, b):
    """Convert RGB to HSV. All values are floats in 0..1; grays get hue 0.0. Returns (h, s, v)."""
    high = max(r, g, b)
    low = min(r, g, b)
    if high == low:
        return (0.0, 0.0, high)
    d = high - low
    s = d / high
    if high == r:
        h = ((g - b) / d) % 6.0
    elif high == g:
        h = (b - r) / d + 2.0
    else:
        h = (r - g) / d + 4.0
    return (h / 6.0, s, high)
