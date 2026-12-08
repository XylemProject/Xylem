// xylem:job xylem:math.project_2d
// xylem:function project_2d_dart

(double, double) project_2d_dart(double vx, double vy, double ox, double oy) {
  final denom = ox * ox + oy * oy;
  if (denom == 0) {
    return (0.0, 0.0);
  }
  final scale = (vx * ox + vy * oy) / denom;
  return (scale * ox, scale * oy);
}
