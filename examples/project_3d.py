def project_3d(vx, vy, vz, ox, oy, oz):
    """Project vector (vx, vy, vz) onto vector (ox, oy, oz). Returns a tuple. Projecting onto the zero vector returns (0.0, 0.0, 0.0)."""
    denom = ox * ox + oy * oy + oz * oz
    if denom == 0:
        return (0.0, 0.0, 0.0)
    scale = (vx * ox + vy * oy + vz * oz) / denom
    return (scale * ox, scale * oy, scale * oz)
