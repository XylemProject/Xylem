def spring_damp(current, target, velocity, omega, dt):
    """Critically damped spring step toward target (Game Programming Gems 4 SmoothCD form). omega is the spring frequency. Returns (new_current, new_velocity)."""
    x = omega * dt
    decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
    change = current - target
    temp = (velocity + omega * change) * dt
    new_velocity = (velocity - omega * temp) * decay
    new_current = target + (change + temp) * decay
    return (new_current, new_velocity)
