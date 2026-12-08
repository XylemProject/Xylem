// xylem:job xylem:math.pulse
// xylem:function pulse_cpp
// xylem:signature double(double, double, double)

extern "C" double pulse_cpp(double x, double low, double high) {
    return (low <= x && x <= high) ? 1.0 : 0.0;
}
