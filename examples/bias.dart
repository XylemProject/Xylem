// xylem:job xylem:math.bias
// xylem:function bias_dart

import 'dart:math' as math;

double bias_dart(double x, double bias) => _pow(x, math.log(bias) / math.log(0.5));

double _pow(double a, double b) => math.pow(a, b).toDouble();
