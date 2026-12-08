// xylem:job xylem:math.expo_in
// xylem:function expo_in_dart

import 'dart:math' as math;

double expo_in_dart(double t) => t == 0 ? 0 : _pow(2, 10 * (t - 1));

double _pow(double a, double b) => math.pow(a, b).toDouble();
