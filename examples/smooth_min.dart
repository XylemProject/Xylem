// xylem:job xylem:math.smooth_min
// xylem:function smooth_min_dart

double smooth_min_dart(double a, double b, double k) {
  if (k <= 0) {
    return _min(a, b);
  }
  final h = _max(k - (a - b).abs(), 0) / k;
  return _min(a, b) - h * h * k * 0.25;
}

double _max(double a, double b) => b > a ? b : a;

double _min(double a, double b) => b < a ? b : a;
