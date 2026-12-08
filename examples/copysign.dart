// xylem:job xylem:math.copysign
// xylem:function copysign_dart

double? copysign_dart(double x, double y) {
  if (!(x.isFinite && y.isFinite)) {
    return null;
  }
  if (y < 0) {
    return -x.abs();
  }
  return x.abs();
}
