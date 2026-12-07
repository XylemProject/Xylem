import math


def look_direction_2d(from_x, from_y, to_x, to_y):
    """Angle in radians, in (-pi, pi], of the direction from (from_x, from_y) to (to_x, to_y). Same point gives 0.0."""
    return math.atan2(to_y - from_y, to_x - from_x)
