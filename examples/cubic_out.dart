// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_dart

import 'dart:math' as math;

double cubic_out_dart(double t) => 1 - _pow(1 - t, 3);

double _pow(double a, double b) => math.pow(a, b).toDouble();
