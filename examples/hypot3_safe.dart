// xylem:job xylem:math.hypot3_safe
// xylem:function hypot3_safe_dart

import 'dart:math' as math;

double? hypot3_safe_dart(double? a, double? b, double? c) {
  if (a == null || b == null || c == null) {
    return null;
  }
  if (!(a.isFinite && b.isFinite && c.isFinite)) {
    return null;
  }
  return math.sqrt(a * a + b * b + c * c);
}
