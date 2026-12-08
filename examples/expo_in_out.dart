// xylem:job xylem:math.expo_in_out
// xylem:function expo_in_out_dart

import 'dart:math' as math;

double expo_in_out_dart(double t) => t == 0 ? 0 : t == 1 ? 1 : t < 0.5 ? 0.5 * _pow(2, 20 * t - 10) : 1 - 0.5 * _pow(2, -20 * t + 10);

double _pow(double a, double b) => math.pow(a, b).toDouble();
