// xylem:job xylem:math.gain
// xylem:function gain_dart

import 'dart:math' as math;

double gain_dart(double x) => x < 0.5 ? 0.5 * _pow(2 * x, 0.5) : 1 - 0.5 * _pow(2 * (1 - x), 0.5);

double _pow(double a, double b) => math.pow(a, b).toDouble();
