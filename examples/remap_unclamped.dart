// xylem:job xylem:math.remap_unclamped
// xylem:function remap_unclamped_dart

double? remap_unclamped_dart(double x, double inMin, double inMax, double outMin, double outMax) {
  if (inMin == inMax) {
    return null;
  }
  return outMin + (outMax - outMin) * (x - inMin) / (inMax - inMin);
}
