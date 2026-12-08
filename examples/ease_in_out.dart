// xylem:job xylem:math.ease_in_out
// xylem:function ease_in_out_dart

double ease_in_out_dart(double t) => t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
