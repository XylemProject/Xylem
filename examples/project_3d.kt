// xylem:job xylem:math.project_3d
// xylem:function project_3d_kt

fun project_3d_kt(vx: Double, vy: Double, vz: Double, ox: Double, oy: Double, oz: Double): Triple<Double, Double, Double> {
    val denom = ox * ox + oy * oy + oz * oz
    if (denom == 0.0) {
        return Triple(0.0, 0.0, 0.0)
    }
    val scale = (vx * ox + vy * oy + vz * oz) / denom
    return Triple(scale * ox, scale * oy, scale * oz)
}
