// xylem:job xylem:math.max3
// xylem:function max3_dart

double max3_dart(double x, double y, double z) {
  final m = x >= y ? x : y;
  return m >= z ? m : z;
}
