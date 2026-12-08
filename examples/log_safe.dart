// xylem:job xylem:math.log_safe
// xylem:function log_safe_dart

import 'dart:math' as math;

double? log_safe_dart(double x) {
  if (!x.isFinite || x <= 0) {
    return null;
  }
  return math.log(x);
}
