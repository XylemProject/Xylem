// xylem:job xylem:math.lerp_safe
// xylem:function lerp_safe_dart

double? lerp_safe_dart(double start, double end, double t) {
  if (!(start.isFinite && end.isFinite && t.isFinite)) {
    return null;
  }
  return start + (end - start) * t;
}
