// xylem:job xylem:math.wrap_pi
// xylem:function wrap_pi_dart

import 'dart:math' as math;

double wrap_pi_dart(double a) {
  var r = _pyMod(a, 2 * math.pi);
  if (r > math.pi) {
    r -= 2 * math.pi;
  }
  return r;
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
