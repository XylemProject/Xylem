// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_kt

fun reflect_3d_kt(vx: Double, vy: Double, vz: Double, nx: Double, ny: Double, nz: Double): Triple<Double, Double, Double> {
    val d = vx * nx + vy * ny + vz * nz
    return Triple(vx - 2.0 * d * nx, vy - 2.0 * d * ny, vz - 2.0 * d * nz)
}
