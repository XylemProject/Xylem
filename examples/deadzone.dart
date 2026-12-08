// xylem:job xylem:math.deadzone
// xylem:function deadzone_dart

double deadzone_dart(double value, double threshold) {
  if (threshold < 0) {
    threshold = -threshold;
  }
  if (value < 0) {
    if (-value <= threshold) {
      return 0;
    }
    return value;
  }
  if (value <= threshold) {
    return 0;
  }
  return value;
}
