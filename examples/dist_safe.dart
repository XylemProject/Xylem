// xylem:job xylem:math.dist_safe
// xylem:function dist_safe_dart

import 'dart:math' as math;

double? dist_safe_dart(double? x1, double? y1, double? x2, double? y2) {
  if (x1 == null || y1 == null || x2 == null || y2 == null) {
    return null;
  }
  if (!(x1.isFinite && y1.isFinite && x2.isFinite && y2.isFinite)) {
    return null;
  }
  return _hypot(x2 - x1, y2 - y1);
}

double _hypot(double a, double b) => math.sqrt(a * a + b * b);
