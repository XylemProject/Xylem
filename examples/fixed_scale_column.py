Q16_MAX = 0x7FFFFFFF
Q16_MIN = -0x80000000


def fixed_scale_column(column_height, distance, screen_height):
    """On-screen height of a wall column for a raycasting renderer: screen_height * column_height / distance, all Q16.16. Truncates toward zero and saturates to int32. A distance <= 0 returns screen_height (a safe full-screen cap instead of a divide by zero)."""
    if distance <= 0:
        return screen_height
    # Q16.16 * Q16.16 is Q32.32 (|p| <= 2^62, fits int64); dividing that by
    # a Q16.16 distance gives Q16.16 directly, with a single rounding.
    p = screen_height * column_height
    q = abs(p) // distance
    if p < 0:
        q = -q
    if q > Q16_MAX:
        return Q16_MAX
    if q < Q16_MIN:
        return Q16_MIN
    return q
