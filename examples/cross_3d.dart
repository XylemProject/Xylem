// xylem:job xylem:math.cross_3d
// xylem:function cross_3d_dart

(double, double, double) cross_3d_dart(double x1, double y1, double z1, double x2, double y2, double z2) {
  return (y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2);
}
