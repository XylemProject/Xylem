// xylem:job xylem:math.median3
// xylem:function median3_dart

double median3_dart(double x, double y, double z) {
  if (x > y) {
    final tmp = x;
    x = y;
    y = tmp;
  }
  if (y > z) {
    final tmp = y;
    y = z;
    z = tmp;
  }
  if (x > y) {
    final tmp = x;
    x = y;
    y = tmp;
  }
  return y;
}
