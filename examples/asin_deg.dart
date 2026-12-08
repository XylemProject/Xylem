// xylem:job xylem:math.asin_deg
// xylem:function asin_deg_dart

import 'dart:math' as math;

double? asin_deg_dart(double x) {
  if (x < -1 || x > 1) {
    return null;
  }
  return _degrees(math.asin(x));
}

double _degrees(double x) => x * (180.0 / math.pi);
