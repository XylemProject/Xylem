import math


def rotate_vector_2d(vx, vy, angle_radians):
    """Rotate the 2D vector (vx, vy) counter-clockwise by angle_radians. Returns a tuple."""
    c = math.cos(angle_radians)
    s = math.sin(angle_radians)
    return (vx * c - vy * s, vx * s + vy * c)
