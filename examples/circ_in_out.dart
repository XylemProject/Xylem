// xylem:job xylem:math.circ_in_out
// xylem:function circ_in_out_dart

import 'dart:math' as math;

double circ_in_out_dart(double t) => t < 0.5 ? 0.5 * (1 - _pow(1 - 2 * t, 0.5)) : 0.5 * (_pow(2 * t - 1, 0.5) + 1);

double _pow(double a, double b) => math.pow(a, b).toDouble();
