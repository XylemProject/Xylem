// xylem:job xylem:math.smootherstep_unclamped
// xylem:function smootherstep_unclamped_dart

double? smootherstep_unclamped_dart(double edge0, double edge1, double x) {
  if (edge0 == edge1) {
    return null;
  }
  final t = (x - edge0) / (edge1 - edge0);
  return t * t * t * (t * (t * 6 - 15) + 10);
}
