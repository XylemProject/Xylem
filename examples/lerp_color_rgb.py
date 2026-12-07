def lerp_color_rgb(r1, g1, b1, r2, g2, b2, t):
    """Linear blend from color (r1, g1, b1) to (r2, g2, b2) by t. Channels are floats in 0..1; t is not clamped. Returns a tuple."""
    return (r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t)
