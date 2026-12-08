// xylem:job xylem:math.remap
// xylem:function remap_dart

double remap_dart(double x, double inMin, double inMax, double outMin, double outMax) => (x - inMin) / (inMax - inMin) * (outMax - outMin) + outMin;
