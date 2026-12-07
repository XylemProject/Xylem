def circle_aabb(cx, cy, cr, ax, ay, aw, ah):
    """Return True if a circle overlaps or touches an axis-aligned box with corner (ax, ay), width aw, height ah."""
    nearest_x = min(max(cx, ax), ax + aw)
    nearest_y = min(max(cy, ay), ay + ah)
    dx = cx - nearest_x
    dy = cy - nearest_y
    return dx * dx + dy * dy <= cr * cr
