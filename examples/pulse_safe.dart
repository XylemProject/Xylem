// xylem:job xylem:math.pulse_safe
// xylem:function pulse_safe_dart

int? pulse_safe_dart(double x, double duty) {
  if (!(x.isFinite && duty.isFinite)) {
    return null;
  }
  if (duty <= 0 || duty >= 1) {
    return null;
  }
  return _pyMod(x, 1) < duty ? 1 : 0;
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
