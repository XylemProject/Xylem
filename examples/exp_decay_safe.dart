// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_dart

import 'dart:math' as math;

double? exp_decay_safe_dart(double value, double rate, double t) {
  if (!(value.isFinite && rate.isFinite && t.isFinite)) {
    return null;
  }
  if (t < 0) {
    return null;
  }
  return value * math.exp(-rate * t);
}
