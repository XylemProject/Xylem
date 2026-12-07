def point_in_circle(px, py, cx, cy, cr):
    """Return True if point (px, py) is inside or on the circle at (cx, cy) with radius cr."""
    dx = px - cx
    dy = py - cy
    return dx * dx + dy * dy <= cr * cr
