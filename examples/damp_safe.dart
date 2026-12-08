// xylem:job xylem:math.damp_safe
// xylem:function damp_safe_dart

import 'dart:math' as math;

double? damp_safe_dart(double current, double target, double rate, double dt) {
  if (!(current.isFinite && target.isFinite && rate.isFinite && dt.isFinite)) {
    return null;
  }
  if (dt <= 0) {
    return null;
  }
  return current + (target - current) * (1 - math.exp(-rate * dt));
}
