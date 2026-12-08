// xylem:job xylem:math.length_3d
// xylem:function length_3d_dart

import 'dart:math' as math;

double length_3d_dart(double x, double y, double z) {
  return math.sqrt(x * x + y * y + z * z);
}
