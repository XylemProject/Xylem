// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_dart

double wrap_value_dart(double value, double low, double high) {
  final span = high - low;
  if (span == 0) {
    return low;
  }
  final offset = value - low;
  return low + _pyMod(offset, span);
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
