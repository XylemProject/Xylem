// xylem:job xylem:math.cubic
// xylem:function cubic_cpp
// xylem:signature double(double)

extern "C" double cubic_cpp(double t) {
    return t * t * t;
}
