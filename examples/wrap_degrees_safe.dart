// xylem:job xylem:math.wrap_degrees_safe
// xylem:function wrap_degrees_safe_dart

double? wrap_degrees_safe_dart(double d) {
  if (!d.isFinite) {
    return null;
  }
  return _pyMod(d + 180, 360) - 180;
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
