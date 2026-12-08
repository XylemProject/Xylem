// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_dart

import 'dart:math' as math;

double? bias_safe_dart(double x, double bias) {
  if (!(x.isFinite && bias.isFinite)) {
    return null;
  }
  return _pow(x, math.log(bias) / math.log(0.5));
}

double _pow(double a, double b) => math.pow(a, b).toDouble();
