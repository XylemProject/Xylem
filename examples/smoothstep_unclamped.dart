// xylem:job xylem:math.smoothstep_unclamped
// xylem:function smoothstep_unclamped_dart

double? smoothstep_unclamped_dart(double edge0, double edge1, double x) {
  if (edge0 == edge1) {
    return null;
  }
  final t = (x - edge0) / (edge1 - edge0);
  return t * t * (3 - 2 * t);
}
