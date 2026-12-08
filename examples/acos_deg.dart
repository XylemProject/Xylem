// xylem:job xylem:math.acos_deg
// xylem:function acos_deg_dart

import 'dart:math' as math;

double? acos_deg_dart(double x) {
  if (x < -1 || x > 1) {
    return null;
  }
  return _degrees(math.acos(x));
}

double _degrees(double x) => x * (180.0 / math.pi);
