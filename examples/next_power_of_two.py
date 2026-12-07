def next_power_of_two(n):
    """Smallest power of two that is >= n. Returns 1 for n <= 1."""
    p = 1
    while p < n:
        p *= 2
    return p
