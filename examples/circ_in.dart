// xylem:job xylem:math.circ_in
// xylem:function circ_in_dart

import 'dart:math' as math;

double circ_in_dart(double t) => 1 - _pow(1 - t, 0.5);

double _pow(double a, double b) => math.pow(a, b).toDouble();
