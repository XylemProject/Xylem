// xylem:job xylem:math.hermite
// xylem:function hermite_cpp
// xylem:signature double(double)

extern "C" double hermite_cpp(double t) {
    return t * t * (3.0 - 2.0 * t);
}
