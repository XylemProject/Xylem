// xylem:job xylem:math.square_wave_safe
// xylem:function square_wave_safe_dart

int? square_wave_safe_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  return _pyMod(x, 2) < 1 ? 1 : 0;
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
