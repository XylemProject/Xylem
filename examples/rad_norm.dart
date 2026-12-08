// xylem:job xylem:math.rad_norm
// xylem:function rad_norm_dart

import 'dart:math' as math;

double rad_norm_dart(double r) => _pyMod(r, 2 * math.pi);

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
