// xylem:job xylem:math.triangle_wave_safe
// xylem:function triangle_wave_safe_dart

double? triangle_wave_safe_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  return 1 - (2 * _pyMod(x, 1) - 1).abs();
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
