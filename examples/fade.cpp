// xylem:job xylem:math.fade
// xylem:function fade_cpp
// xylem:signature double(double)

extern "C" double fade_cpp(double t) {
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0);
}
