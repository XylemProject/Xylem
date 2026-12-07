import math


def normalize_3d(x, y, z):
    """Unit vector in the direction of (x, y, z), as a tuple. The zero vector returns (0.0, 0.0, 0.0)."""
    length = math.sqrt(x * x + y * y + z * z)
    if length == 0:
        return (0.0, 0.0, 0.0)
    return (x / length, y / length, z / length)
