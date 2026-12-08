// xylem:job xylem:math.damp
// xylem:function damp_dart

import 'dart:math' as math;

double damp_dart(double current, double target, double rate, double dt) => current + (target - current) * (1 - math.exp(-rate * dt));
