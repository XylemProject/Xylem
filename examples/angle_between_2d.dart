// xylem:job xylem:math.angle_between_2d
// xylem:function angle_between_2d_dart

import 'dart:math' as math;

double angle_between_2d_dart(double x1, double y1, double x2, double y2) {
  return math.atan2((x1 * y2 - y1 * x2).abs(), x1 * x2 + y1 * y2);
}
