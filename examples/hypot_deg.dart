// xylem:job xylem:math.hypot_deg
// xylem:function hypot_deg_dart

import 'dart:math' as math;

double? hypot_deg_dart(double a, double b) {
  final h = _hypot(a, b);
  if (h == 0) {
    return null;
  }
  return _degrees(math.asin(a / h));
}

double _degrees(double x) => x * (180.0 / math.pi);

double _hypot(double a, double b) => math.sqrt(a * a + b * b);
