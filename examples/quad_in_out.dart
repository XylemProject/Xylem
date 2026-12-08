// xylem:job xylem:math.quad_in_out
// xylem:function quad_in_out_dart

double quad_in_out_dart(double t) => t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
