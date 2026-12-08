// xylem:job xylem:math.deg_lerp
// xylem:function deg_lerp_dart

double deg_lerp_dart(double a, double b, double t) {
  final d = _pyMod(b - a + 180, 360) - 180;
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
