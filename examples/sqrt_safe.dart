// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_dart

import 'dart:math' as math;

double? sqrt_safe_dart(double x) {
  if (x < 0) {
    return null;
  }
  return math.sqrt(x);
}
