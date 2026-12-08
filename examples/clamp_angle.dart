// xylem:job xylem:math.clamp_angle
// xylem:function clamp_angle_dart

double clamp_angle_dart(double a, double lo, double hi) {
  final span = _pyMod(hi - lo, 360);
  final off = _pyMod(a - lo, 360);
  if (off <= span) {
    return _pyMod(lo + off, 360);
  }
  if (off - span <= 360 - off) {
    return _pyMod(hi, 360);
  }
  return _pyMod(lo, 360);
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
