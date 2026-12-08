// xylem:job xylem:math.smootherstep
// xylem:function smootherstep_dart

double smootherstep_dart(double edge0, double edge1, double x) {
  final t = (x - edge0) / (edge1 - edge0);
  return 0 <= t && t <= 1 ? t * t * t * (t * (t * 6 - 15) + 10) : t < 0 ? 0 : 1;
}
