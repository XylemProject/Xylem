// xylem:job xylem:math.square_wave_1
// xylem:function square_wave_1_dart

int square_wave_1_dart(double x) => _pyMod(x, 1) < 0.5 ? 1 : 0;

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
