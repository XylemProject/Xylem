def circle_circle(c1x, c1y, r1, c2x, c2y, r2):
    """Return True if two circles overlap or touch."""
    dx = c2x - c1x
    dy = c2y - c1y
    reach = r1 + r2
    return dx * dx + dy * dy <= reach * reach
