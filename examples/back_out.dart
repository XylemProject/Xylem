// xylem:job xylem:math.back_out
// xylem:function back_out_dart

import 'dart:math' as math;

double back_out_dart(double t) => 1 + _pow(t - 1, 2) * (2.70158 * (t - 1) + 1.70158);

double _pow(double a, double b) => math.pow(a, b).toDouble();
