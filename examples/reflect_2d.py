def reflect_2d(vx, vy, nx, ny):
    """Reflect vector (vx, vy) off a surface with unit normal (nx, ny): v - 2 * dot(v, n) * n. Returns a tuple."""
    d = vx * nx + vy * ny
    return (vx - 2 * d * nx, vy - 2 * d * ny)
