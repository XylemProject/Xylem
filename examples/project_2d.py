def project_2d(vx, vy, ox, oy):
    """Project vector (vx, vy) onto vector (ox, oy). Returns a tuple. Projecting onto the zero vector returns (0.0, 0.0)."""
    denom = ox * ox + oy * oy
    if denom == 0:
        return (0.0, 0.0)
    scale = (vx * ox + vy * oy) / denom
    return (scale * ox, scale * oy)
