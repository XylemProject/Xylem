// xylem:job xylem:math.min3
// xylem:function min3_dart

double min3_dart(double x, double y, double z) {
  final m = x <= y ? x : y;
  return m <= z ? m : z;
}
