// xylem:job xylem:math.sin_deg
// xylem:function sin_deg_dart

import 'dart:math' as math;

double sin_deg_dart(double d) => math.sin(_radians(d));

double _radians(double x) => x * (math.pi / 180.0);
