// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_dart

import 'dart:math' as math;

double elastic_out_dart(double t) => t == 0 ? 0 : t == 1 ? 1 : _pow(2, -10 * t) * _pow(t * 10 - 0.75, 0.5) + 1;

double _pow(double a, double b) => math.pow(a, b).toDouble();
