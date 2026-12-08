// xylem:job xylem:math.expm1
// xylem:function expm1_dart

import 'dart:math' as math;

double? expm1_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  return _expm1(x);
}

double _expm1(double x) {
  // Kahan's expm1 from exp: exact for tiny x, no cancellation loss.
  final u = math.exp(x);
  if (u == 1.0) {
    return x;
  }
  final um1 = u - 1.0;
  if (um1 == -1.0) {
    return -1.0;
  }
  return um1 * x / math.log(u);
}
