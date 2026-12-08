// xylem:job xylem:math.ease_out
// xylem:function ease_out_cpp
// xylem:signature double(double)

extern "C" double ease_out_cpp(double t) {
    return t * (2.0 - t);
}
