// xylem:job xylem:math.inverse_lerp_safe
// xylem:function inverse_lerp_safe_dart

double? inverse_lerp_safe_dart(double a, double b, double x) {
  if (!(a.isFinite && b.isFinite && x.isFinite)) {
    return null;
  }
  if (a == b) {
    return null;
  }
  return (x - a) / (b - a);
}
