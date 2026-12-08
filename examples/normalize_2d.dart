// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_dart

import 'dart:math' as math;

(double, double) normalize_2d_dart(double x, double y) {
  final length = math.sqrt(x * x + y * y);
  if (length == 0) {
    return (0.0, 0.0);
  }
  return (x / length, y / length);
}
