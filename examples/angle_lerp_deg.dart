// xylem:job xylem:math.angle_lerp_deg
// xylem:function angle_lerp_deg_dart

double angle_lerp_deg_dart(double a, double b, double t) {
  final diff = _pyMod(b - a + 180, 360) - 180;
  return _pyMod(a + diff * t, 360);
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
