Q16_ONE = 0x10000


def fixed_circle_circle(ax, ay, ar, bx, by, br):
    """Return 1.0 (Q16.16) if two Q16.16 circles overlap or touch, else 0. Compares squared center distance with the squared radius sum, exactly, with no square root. Same test as circle_circle."""
    # Exact on the raw integers: dx^2 + dy^2 <= (ar + br)^2. No rounding, so
    # tangent circles always count as touching. In C the sum can need 65 bits;
    # do it as: reject if |dx| or |dy| > |reach|, then compare
    # (reach - |dx|) * (reach + |dx|) >= dy^2 in uint64.
    dx = bx - ax
    dy = by - ay
    reach = ar + br
    if dx * dx + dy * dy <= reach * reach:
        return Q16_ONE
    return 0
