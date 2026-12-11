Q16_MAX = 0x7FFFFFFF


def fixed_approach(current, target, max_delta):
    """Move a Q16.16 current toward target by at most max_delta, never past target. A negative max_delta counts as its absolute value."""
    step = max_delta
    if step < 0:
        step = -step
        if step > Q16_MAX:
            step = Q16_MAX
    # Compare the gap, not current + step, so the sum can never overflow.
    if current < target:
        if target - current <= step:
            return target
        return current + step
    if current - target <= step:
        return target
    return current - step
