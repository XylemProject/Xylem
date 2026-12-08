// xylem:job xylem:math.radians
// xylem:function radians_dart

import 'dart:math' as math;

double radians_dart(double d) => _radians(d);

double _radians(double x) => x * (math.pi / 180.0);
