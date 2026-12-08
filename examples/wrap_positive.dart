// xylem:job xylem:math.wrap_positive
// xylem:function wrap_positive_dart

double wrap_positive_dart(double x, double period) => _pyMod(x, period);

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
