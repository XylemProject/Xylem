// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_dart

import 'dart:math' as math;

double pow_safe_dart(double base, double exponent) {
  // float(exponent).is_integer(): finite and whole.
  if (base < 0 && !(exponent.isFinite && exponent == exponent.truncateToDouble())) {
    return 0.0;
  }
  return _pow(base, exponent);
}

double _pow(double a, double b) => math.pow(a, b).toDouble();
