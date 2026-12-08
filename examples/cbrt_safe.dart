// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_dart

import 'dart:math' as math;

double? cbrt_safe_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  return _copysign(_pow(x.abs(), 1 / 3), x);
}

double _pow(double a, double b) => math.pow(a, b).toDouble();

double _copysign(double m, double s) => s.isNegative ? -m.abs() : m.abs();
