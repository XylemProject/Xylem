// xylem:job xylem:math.dist
// xylem:function dist_dart

import 'dart:math' as math;

double dist_dart(double x1, double y1, double x2, double y2) => _hypot(x2 - x1, y2 - y1);

double _hypot(double a, double b) => math.sqrt(a * a + b * b);
