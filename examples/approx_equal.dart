// xylem:job xylem:math.approx_equal
// xylem:function approx_equal_dart

bool? approx_equal_dart(double x, double y, double eps) {
  if (!(x.isFinite && y.isFinite && eps.isFinite) || eps < 0) {
    return null;
  }
  return (x - y).abs() <= eps;
}
