// xylem:job xylem:math.reflect_2d
// xylem:function reflect_2d_dart

(double, double) reflect_2d_dart(double vx, double vy, double nx, double ny) {
  final d = vx * nx + vy * ny;
  return (vx - 2 * d * nx, vy - 2 * d * ny);
}
