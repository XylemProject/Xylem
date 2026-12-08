// xylem:job xylem:math.quad_out
// xylem:function quad_out_cpp
// xylem:signature double(double)

extern "C" double quad_out_cpp(double t) {
    return t * (2.0 - t);
}
