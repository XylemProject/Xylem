// xylem:job xylem:math.clamp01
// xylem:function clamp01_dart

double clamp01_dart(double x) => x < 0 ? 0 : x > 1 ? 1 : x;
