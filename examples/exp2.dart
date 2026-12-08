// xylem:job xylem:math.exp2
// xylem:function exp2_dart

import 'dart:math' as math;

double exp2_dart(double x) => _pow(2, x);

double _pow(double a, double b) => math.pow(a, b).toDouble();
