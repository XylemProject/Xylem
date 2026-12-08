// xylem:job xylem:physics.point_in_circle
// xylem:function point_in_circle_dart

bool point_in_circle_dart(double px, double py, double cx, double cy, double cr) {
  final dx = px - cx;
  final dy = py - cy;
  return dx * dx + dy * dy <= cr * cr;
}
