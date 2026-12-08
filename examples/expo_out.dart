// xylem:job xylem:math.expo_out
// xylem:function expo_out_dart

import 'dart:math' as math;

double expo_out_dart(double t) => t == 1 ? 1 : 1 - _pow(2, -10 * t);

double _pow(double a, double b) => math.pow(a, b).toDouble();
