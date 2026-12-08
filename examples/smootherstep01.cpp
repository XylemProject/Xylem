// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_cpp
// xylem:signature double(double)

extern "C" double smootherstep01_cpp(double t) {
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
}
