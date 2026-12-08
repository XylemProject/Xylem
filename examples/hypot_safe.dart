// xylem:job xylem:math.hypot_safe
// xylem:function hypot_safe_dart

import 'dart:math' as math;

double? hypot_safe_dart(double? a, double? b) {
  if (a == null || b == null) {
    return null;
  }
  if (!(a.isFinite && b.isFinite)) {
    return null;
  }
  return _hypot(a, b);
}

double _hypot(double a, double b) => math.sqrt(a * a + b * b);
