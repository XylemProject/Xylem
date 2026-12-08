// xylem:job xylem:math.smootherstep_safe
// xylem:function smootherstep_safe_dart

double? smootherstep_safe_dart(double edge0, double edge1, double x) {
  if (!(edge0.isFinite && edge1.isFinite && x.isFinite)) {
    return null;
  }
  if (edge0 == edge1) {
    return null;
  }
  final t = (x - edge0) / (edge1 - edge0);
  if (t < 0) {
    return 0.0;
  }
  if (t > 1) {
    return 1.0;
  }
  return t * t * t * (t * (t * 6 - 15) + 10);
}
