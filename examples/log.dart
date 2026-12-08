// xylem:job xylem:math.log
// xylem:function log_dart

import 'dart:math' as math;

double? log_dart(double x) {
  if (x <= 0) {
    return null;
  }
  return math.log(x);
}
