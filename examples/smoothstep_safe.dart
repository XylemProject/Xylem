// xylem:job xylem:math.smoothstep_safe
// xylem:function smoothstep_safe_dart

double? smoothstep_safe_dart(double edge0, double edge1, double x) {
  if (!(edge0.isFinite && edge1.isFinite && x.isFinite)) {
    return null;
  }
  if (edge0 == edge1) {
    return null;
  }
  var t = (x - edge0) / (edge1 - edge0);
  if (t < 0) {
    t = 0;
  }
  if (t > 1) {
    t = 1;
  }
  return t * t * (3 - 2 * t);
}
