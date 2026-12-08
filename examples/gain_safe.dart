// xylem:job xylem:math.gain_safe
// xylem:function gain_safe_dart

import 'dart:math' as math;

double? gain_safe_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  return x < 0.5 ? 0.5 * _pow(2 * x, 0.5) : 1 - 0.5 * _pow(2 * (1 - x), 0.5);
}

double _pow(double a, double b) => math.pow(a, b).toDouble();
