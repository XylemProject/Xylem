// xylem:job xylem:math.pow
// xylem:function pow_dart

import 'dart:math' as math;

double pow_dart(double x, double y) => _pow(x, y);

double _pow(double a, double b) => math.pow(a, b).toDouble();
