// xylem:job xylem:math.remap_safe
// xylem:function remap_safe_dart

double? remap_safe_dart(double x, double inMin, double inMax, double outMin, double outMax) {
  if (!(x.isFinite && inMin.isFinite && inMax.isFinite && outMin.isFinite && outMax.isFinite)) {
    return null;
  }
  if (inMin == inMax) {
    return null;
  }
  return outMin + (outMax - outMin) * (x - inMin) / (inMax - inMin);
}
