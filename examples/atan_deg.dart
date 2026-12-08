// xylem:job xylem:math.atan_deg
// xylem:function atan_deg_dart

import 'dart:math' as math;

double? atan_deg_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  return _degrees(math.atan(x));
}

double _degrees(double x) => x * (180.0 / math.pi);
