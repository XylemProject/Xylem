// xylem:job xylem:physics.circle_circle
// xylem:function circle_circle_dart

bool circle_circle_dart(double c1x, double c1y, double r1, double c2x, double c2y, double r2) {
  final dx = c2x - c1x;
  final dy = c2y - c1y;
  final reach = r1 + r2;
  return dx * dx + dy * dy <= reach * reach;
}
