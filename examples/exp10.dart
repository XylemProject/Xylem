// xylem:job xylem:math.exp10
// xylem:function exp10_dart

import 'dart:math' as math;

double exp10_dart(double x) => _pow(10, x);

double _pow(double a, double b) => math.pow(a, b).toDouble();
