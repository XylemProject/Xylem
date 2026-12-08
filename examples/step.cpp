// xylem:job xylem:math.step
// xylem:function step_cpp
// xylem:signature double(double, double)

extern "C" double step_cpp(double edge, double x) {
    return (x < edge) ? 0.0 : 1.0;
}
