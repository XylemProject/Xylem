// xylem:job xylem:math.lerp_angle
// xylem:function lerp_angle_dart

import 'dart:math' as math;

double lerp_angle_dart(double a, double b, double t) {
  final d = _pyMod(b - a + math.pi, 2 * math.pi) - math.pi;
  return a + d * t;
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
