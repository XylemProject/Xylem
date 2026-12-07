def point_in_aabb(px, py, ax, ay, aw, ah):
    """Return True if point (px, py) is inside or on the edge of the box with corner (ax, ay), width aw, height ah."""
    return ax <= px <= ax + aw and ay <= py <= ay + ah
