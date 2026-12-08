// xylem:job xylem:math.cos_deg
// xylem:function cos_deg_dart

import 'dart:math' as math;

double cos_deg_dart(double d) => math.cos(_radians(d));

double _radians(double x) => x * (math.pi / 180.0);
