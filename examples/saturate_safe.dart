// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_dart

double? saturate_safe_dart(double value) {
  if (!value.isFinite) {
    return null;
  }
  if (value < 0) {
    return 0;
  }
  if (value > 1) {
    return 1;
  }
  return value;
}
