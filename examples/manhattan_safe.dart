// xylem:job xylem:math.manhattan_safe
// xylem:function manhattan_safe_dart

double? manhattan_safe_dart(double? x1, double? y1, double? x2, double? y2) {
  if (x1 == null || y1 == null || x2 == null || y2 == null) {
    return null;
  }
  if (!(x1.isFinite && y1.isFinite && x2.isFinite && y2.isFinite)) {
    return null;
  }
  return (x2 - x1).abs() + (y2 - y1).abs();
}
