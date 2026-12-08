// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_dart

import 'dart:math' as math;

double sine_in_out_dart(double t) => 0.5 * (1 - math.cos(math.pi * t));
