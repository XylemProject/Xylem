// xylem:job xylem:math.sinc
// xylem:function sinc_dart

import 'dart:math' as math;

double? sinc_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  if (x == 0) {
    return 1.0;
  }
  return math.sin(x) / x;
}
