def spring_damper(current, target, velocity, k, damping, dt):
    """One semi-implicit Euler step of a unit-mass spring with stiffness k and damping toward target. Returns (new_current, new_velocity)."""
    accel = k * (target - current) - damping * velocity
    new_velocity = velocity + accel * dt
    new_current = current + new_velocity * dt
    return (new_current, new_velocity)
