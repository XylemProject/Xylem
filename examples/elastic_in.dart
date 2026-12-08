// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_dart

import 'dart:math' as math;

double elastic_in_dart(double t) => t == 0 ? 0 : t == 1 ? 1 : -(_pow(2, 10 * t - 10)) * _pow(t * 10 - 10.75, 0.5);

double _pow(double a, double b) => math.pow(a, b).toDouble();
