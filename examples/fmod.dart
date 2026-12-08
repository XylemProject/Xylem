// xylem:job xylem:math.fmod
// xylem:function fmod_dart

double? fmod_dart(double x, double y) {
  if (!(x.isFinite && y.isFinite) || y == 0) {
    return null;
  }
  return x.remainder(y);
}
