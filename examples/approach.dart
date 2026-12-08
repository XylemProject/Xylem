// xylem:job xylem:math.approach
// xylem:function approach_dart

double approach_dart(double current, double target, double step) {
  if (step < 0) {
    step = -step;
  }
  if (current < target) {
    final nextValue = current + step;
    if (nextValue > target) {
      return target;
    }
    return nextValue;
  }
  final nextValue = current - step;
  if (nextValue < target) {
    return target;
  }
  return nextValue;
}
