// xylem:job xylem:math.noise01
// xylem:function noise01_dart

double noise01_dart(double x) => _pyMod(x * 12.9898, 1).abs();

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
