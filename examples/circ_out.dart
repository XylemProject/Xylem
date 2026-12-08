// xylem:job xylem:math.circ_out
// xylem:function circ_out_dart

import 'dart:math' as math;

double circ_out_dart(double t) => _pow(t, 0.5);

double _pow(double a, double b) => math.pow(a, b).toDouble();
