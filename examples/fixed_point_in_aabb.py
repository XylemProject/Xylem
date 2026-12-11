Q16_ONE = 0x10000


def fixed_point_in_aabb(px, py, min_x, min_y, max_x, max_y):
    """Return 1.0 (Q16.16) if the Q16.16 point (px, py) is inside or on the edge of the box [min_x, max_x] x [min_y, max_y], else 0. Edges are inclusive, same as point_in_aabb."""
    if min_x <= px <= max_x and min_y <= py <= max_y:
        return Q16_ONE
    return 0
