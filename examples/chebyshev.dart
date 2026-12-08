// xylem:job xylem:math.chebyshev
// xylem:function chebyshev_dart

double chebyshev_dart(double x1, double y1, double x2, double y2) => _max((x2 - x1).abs(), (y2 - y1).abs());

double _max(double a, double b) => b > a ? b : a;
