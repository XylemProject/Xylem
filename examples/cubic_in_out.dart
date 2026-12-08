// xylem:job xylem:math.cubic_in_out
// xylem:function cubic_in_out_dart

import 'dart:math' as math;

double cubic_in_out_dart(double t) => t < 0.5 ? 4 * t * t * t : 1 - 4 * _pow(1 - t, 3);

double _pow(double a, double b) => math.pow(a, b).toDouble();
