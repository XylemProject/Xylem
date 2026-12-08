// xylem:job xylem:math.saturate01
// xylem:function saturate01_dart

double saturate01_dart(double x) => _min(1, _max(0, x));

double _max(double a, double b) => b > a ? b : a;

double _min(double a, double b) => b < a ? b : a;
