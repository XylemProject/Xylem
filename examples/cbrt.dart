// xylem:job xylem:math.cbrt
// xylem:function cbrt_dart

import 'dart:math' as math;

double cbrt_dart(double x) => _copysign(_pow(x.abs(), 1 / 3), x);

double _pow(double a, double b) => math.pow(a, b).toDouble();

double _copysign(double m, double s) => s.isNegative ? -m.abs() : m.abs();
