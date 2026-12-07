// xylem:job xylem:math.smoothstep
// xylem:function smoothstep_dart

double smoothstep_dart(double edge0, double edge1, double x) {
  var t = (x - edge0) / (edge1 - edge0);
  if (t < 0) {
    t = 0;
  }
  if (t > 1) {
    t = 1;
  }
  return t * t * (3 - 2 * t);
}
