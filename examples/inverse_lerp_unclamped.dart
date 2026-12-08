// xylem:job xylem:math.inverse_lerp_unclamped
// xylem:function inverse_lerp_unclamped_dart

double? inverse_lerp_unclamped_dart(double a, double b, double x) {
  if (a == b) {
    return null;
  }
  return (x - a) / (b - a);
}
