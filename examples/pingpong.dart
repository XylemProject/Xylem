// xylem:job xylem:math.pingpong
// xylem:function pingpong_dart

double pingpong_dart(double x, double length) => (_pyMod(x, 2 * length) - length).abs();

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
