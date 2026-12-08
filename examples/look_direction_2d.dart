// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_dart

import 'dart:math' as math;

double look_direction_2d_dart(double from_x, double from_y, double to_x, double to_y) {
  return math.atan2(to_y - from_y, to_x - from_x);
}
