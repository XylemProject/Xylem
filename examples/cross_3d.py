def cross_3d(x1, y1, z1, x2, y2, z2):
    """Cross product of 3D vectors (x1, y1, z1) x (x2, y2, z2), right-handed. Returns a tuple."""
    return (y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2)
