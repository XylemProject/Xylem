def reflect_3d(vx, vy, vz, nx, ny, nz):
    """Reflect vector (vx, vy, vz) off a surface with unit normal (nx, ny, nz): v - 2 * dot(v, n) * n. Returns a tuple."""
    d = vx * nx + vy * ny + vz * nz
    return (vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz)
