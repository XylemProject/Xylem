// xylem:job xylem:math.exp_decay
// xylem:function exp_decay_dart

import 'dart:math' as math;

double exp_decay_dart(double value, double rate, double t) => value * math.exp(-rate * t);
