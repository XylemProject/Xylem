// xylem:job xylem:math.log1p
// xylem:function log1p_dart

import 'dart:math' as math;

double? log1p_dart(double x) {
  if (!x.isFinite || x <= -1) {
    return null;
  }
  return _log1p(x);
}

double _log1p(double x) {
  // Goldberg's log1p from log: corrects the rounding of 1 + x.
  final u = 1.0 + x;
  if (u == 1.0) {
    return x;
  }
  return math.log(u) * x / (u - 1.0);
}
