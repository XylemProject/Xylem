// xylem:job xylem:math.wrap_angle_safe
// xylem:function wrap_angle_safe_dart

import 'dart:math' as math;

double? wrap_angle_safe_dart(double a) {
  if (!a.isFinite) {
    return null;
  }
  return _pyMod(a + math.pi, 2 * math.pi) - math.pi;
}

double _pyMod(double a, double b) {
  // Python float %: fmod, then shift into the divisor's sign.
  var mod = a.remainder(b);
  if (mod != 0) {
    if ((b < 0) != (mod < 0)) {
      mod += b;
    }
  } else {
    mod = b.isNegative ? -0.0 : 0.0;
  }
  return mod;
}
