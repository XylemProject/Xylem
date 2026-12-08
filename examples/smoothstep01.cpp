// xylem:job xylem:math.smoothstep01
// xylem:function smoothstep01_cpp
// xylem:signature double(double)

extern "C" double smoothstep01_cpp(double t) {
    return t * t * (3.0 - 2.0 * t);
}
