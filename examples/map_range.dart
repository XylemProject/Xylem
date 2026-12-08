// xylem:job xylem:math.map_range
// xylem:function map_range_dart

double map_range_dart(double value, double inMin, double inMax, double outMin, double outMax) {
  if (inMax == inMin) {
    return outMin;
  }
  final t = (value - inMin) / (inMax - inMin);
  return outMin + (outMax - outMin) * t;
}
