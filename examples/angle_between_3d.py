import math


def angle_between_3d(x1, y1, z1, x2, y2, z2):
    """Unsigned angle in radians, in [0, pi], between 3D vectors. Zero vectors give 0.0."""
    cx = y1 * z2 - z1 * y2
    cy = z1 * x2 - x1 * z2
    cz = x1 * y2 - y1 * x2
    return math.atan2(math.sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2)
