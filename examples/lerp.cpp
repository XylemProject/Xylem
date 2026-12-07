// xylem:job xylem:math.lerp
// xylem:function lerp_cpp
// xylem:signature double(double, double, double)

extern "C" double lerp_cpp(double start, double end, double t) {
    return start + (end - start) * t;
}
