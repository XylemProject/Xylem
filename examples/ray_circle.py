import math


def ray_circle(rx, ry, rdx, rdy, cx, cy, cr):
    """Ray from (rx, ry) along (rdx, rdy) against the circle at (cx, cy) with radius cr. Returns the smallest t >= 0 where the ray touches the circle (0.0 if it starts inside), or -1.0 for no hit. t is in units of the direction vector."""
    fx = rx - cx
    fy = ry - cy
    c = fx * fx + fy * fy - cr * cr
    if c <= 0:
        return 0.0
    a = rdx * rdx + rdy * rdy
    if a == 0:
        return -1.0
    b = fx * rdx + fy * rdy
    disc = b * b - a * c
    if disc < 0:
        return -1.0
    t = (-b - math.sqrt(disc)) / a
    if t < 0:
        return -1.0
    return t
