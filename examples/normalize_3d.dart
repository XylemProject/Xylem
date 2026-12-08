// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_dart

import 'dart:math' as math;

(double, double, double) normalize_3d_dart(double x, double y, double z) {
  final length = math.sqrt(x * x + y * y + z * z);
  if (length == 0) {
    return (0.0, 0.0, 0.0);
  }
  return (x / length, y / length, z / length);
}
