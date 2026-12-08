// xylem:job xylem:math.reflect_3d
// xylem:function reflect_3d_dart

(double, double, double) reflect_3d_dart(double vx, double vy, double vz, double nx, double ny, double nz) {
  final d = vx * nx + vy * ny + vz * nz;
  return (vx - 2 * d * nx, vy - 2 * d * ny, vz - 2 * d * nz);
}
