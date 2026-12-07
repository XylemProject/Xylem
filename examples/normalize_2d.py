import math


def normalize_2d(x, y):
    """Unit vector in the direction of (x, y), as a tuple. The zero vector returns (0.0, 0.0)."""
    length = math.sqrt(x * x + y * y)
    if length == 0:
        return (0.0, 0.0)
    return (x / length, y / length)
