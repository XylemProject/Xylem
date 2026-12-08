// xylem:job xylem:math.sqrt
// xylem:function sqrt_dart

import 'dart:math' as math;

double sqrt_dart(double x) => _pow(x, 0.5);

double _pow(double a, double b) => math.pow(a, b).toDouble();
