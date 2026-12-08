// xylem:job xylem:math.wrap_180
// xylem:function wrap_180_dart

double wrap_180_dart(double d) {
  var r = _pyMod(d, 360);
  if (r > 180) {
    r -= 360;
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
