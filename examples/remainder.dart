// xylem:job xylem:math.remainder
// xylem:function remainder_dart

double? remainder_dart(double x, double y) {
  if (!(x.isFinite && y.isFinite) || y == 0) {
    return null;
  }
  return _remainder(x, y);
}

double _remainder(double x, double y) {
  // IEEE 754 remainder, same steps as CPython's m_remainder (finite x, nonzero finite y).
  final absx = x.abs();
  final absy = y.abs();
  final m = absx.remainder(absy);
  final c = absy - m;
  double r;
  if (m < c) {
    r = m;
  } else if (m > c) {
    r = -c;
  } else {
    r = m - 2.0 * (0.5 * (absx - m)).remainder(absy);
  }
  return x.isNegative ? -r : r;
}
