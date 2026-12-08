// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_dart

double? mix_safe_dart(double a, double b, double t) {
  if (!(a.isFinite && b.isFinite && t.isFinite)) {
    return null;
  }
  return a + (b - a) * t;
}
