// xylem:job xylem:math.angle_diff_deg
// xylem:function angle_diff_deg_dart

double angle_diff_deg_dart(double a, double b) {
  var d = _pyMod(b - a + 180, 360) - 180;
  if (d == -180) {
    d = 180;
  }
  return d;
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
