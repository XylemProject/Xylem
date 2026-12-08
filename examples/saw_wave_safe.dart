// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_dart

double? saw_wave_safe_dart(double x) {
  if (!x.isFinite) {
    return null;
  }
  return x - x.floor();
}
