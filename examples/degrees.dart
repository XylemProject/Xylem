// xylem:job xylem:math.degrees
// xylem:function degrees_dart

import 'dart:math' as math;

double degrees_dart(double r) => _degrees(r);

double _degrees(double x) => x * (180.0 / math.pi);
