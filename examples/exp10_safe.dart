// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_dart

import 'dart:math' as math;

double? exp10_safe_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  final r = _pow(10.0, x);
  if (r.isInfinite) {
    // Python's math.pow raises OverflowError here.
    return null;
  }
  return r;
}

double _pow(double a, double b) => math.pow(a, b).toDouble();
