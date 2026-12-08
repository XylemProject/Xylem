// xylem:job xylem:math.pulse_wave
// xylem:function pulse_wave_dart

int? pulse_wave_dart(double x, double duty) {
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
