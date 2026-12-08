// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_dart

double? step_unclamped_dart(double edge, double x, double width) {
  if (width <= 0) {
    return null;
  }
  return (x - edge) / width + 0.5;
}
