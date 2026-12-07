import math


def angle_between_2d(x1, y1, x2, y2):
    """Unsigned angle in radians, in [0, pi], between 2D vectors (x1, y1) and (x2, y2). Zero vectors give 0.0."""
    return math.atan2(abs(x1 * y2 - y1 * x2), x1 * x2 + y1 * y2)
