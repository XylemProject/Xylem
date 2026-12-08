// xylem:job xylem:math.noise1
// xylem:function noise1_dart

double noise1_dart(double x) {
  final i = x.floor();
  final f = x - i;
  final a = ((i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
  final b = (((i + 1) * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
  final u = f * f * (3 - 2 * f);
  return a + (b - a) * u;
}
