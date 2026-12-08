// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_dart

import 'dart:math' as math;

double? exp2_safe_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  final r = _pow(2.0, x);
  if (r.isInfinite) {
    // Python's math.pow raises OverflowError here.
    return null;
  }
  return r;
}

double _pow(double a, double b) => math.pow(a, b).toDouble();
