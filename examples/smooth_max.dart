// xylem:job xylem:math.smooth_max
// xylem:function smooth_max_dart

double smooth_max_dart(double a, double b, double k) {
  if (k <= 0) {
    return _max(a, b);
  }
  final h = _max(k - (a - b).abs(), 0) / k;
  return _max(a, b) + h * h * k * 0.25;
}

double _max(double a, double b) => b > a ? b : a;
