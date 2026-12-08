// xylem:job xylem:math.angle_between_3d
// xylem:function angle_between_3d_dart

import 'dart:math' as math;

double angle_between_3d_dart(double x1, double y1, double z1, double x2, double y2, double z2) {
  final cx = y1 * z2 - z1 * y2;
  final cy = z1 * x2 - x1 * z2;
  final cz = x1 * y2 - y1 * x2;
  return math.atan2(math.sqrt(cx * cx + cy * cy + cz * cz), x1 * x2 + y1 * y2 + z1 * z2);
}
