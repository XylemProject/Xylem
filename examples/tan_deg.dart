// xylem:job xylem:math.tan_deg
// xylem:function tan_deg_dart

import 'dart:math' as math;

double? tan_deg_dart(double d) {
  if (_pyMod(d, 180) == 90) {
    return null;
  }
  return math.tan(_radians(d));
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

double _radians(double x) => x * (math.pi / 180.0);
